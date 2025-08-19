package com.example.orders.service;

import com.example.orders.model.Order;
import com.example.orders.repository.OrderRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.*;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class OrderService {
    private final OrderRepository repo;
    private final RabbitTemplate rabbitTemplate;

    public List<Order> listSince(String sinceIso) {
        Instant since = sinceIso != null
                ? LocalDate.parse(sinceIso).atStartOfDay(ZoneOffset.UTC).toInstant()
                : Instant.now().minus(Duration.ofDays(90));
        return repo.findByCreatedAtAfterOrderByCreatedAtAsc(since);
    }

    @Transactional
    public Order create(Order order) {
        if (order.getAmount() == null || order.getAmount().doubleValue() <= 0) {
            throw new IllegalArgumentException("Amount must be positive");
        }
        Order saved = repo.save(order);
        rabbitTemplate.convertAndSend("orders.exchange", "order.created", Map.of(
                "id", saved.getId(),
                "amount", saved.getAmount(),
                "created_at", saved.getCreatedAt().toString()
        ));
        return saved;
    }
}
