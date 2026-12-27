package com.parking.service;

import com.parking.entity.FeeRule;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.LocalDateTime;
import java.time.temporal.ChronoUnit;

/**
 * 停车费计算器（纯算法，不依赖数据库，便于单元测试）。
 *
 * 计费规则：
 * 1. 停放 15 分钟（含）以内免费；
 * 2. 不足 1 小时按 1 小时计；
 * 3. 首小时按 firstHour 收费，超过 1 小时后每小时按 perHour 收费；
 * 4. 每满 24 小时按 dailyCap 封顶计收，不足 24 小时的部分按规则 2、3 计。
 */
public final class FeeCalculator {

    /** 免费时长（分钟） */
    public static final long FREE_MINUTES = 15;

    private FeeCalculator() {
    }

    /**
     * 计算停车费。
     *
     * @param inTime  入场时间
     * @param outTime 出场时间
     * @param rule    该车辆类型对应的收费标准
     * @return 应收费用（保留两位小数）
     * @throws IllegalArgumentException 参数为空或出场时间早于入场时间
     */
    public static BigDecimal calculate(LocalDateTime inTime, LocalDateTime outTime, FeeRule rule) {
        if (inTime == null || outTime == null || rule == null) {
            throw new IllegalArgumentException("入场时间、出场时间与收费标准均不能为空");
        }
        long minutes = ChronoUnit.MINUTES.between(inTime, outTime);
        if (minutes < 0) {
            throw new IllegalArgumentException("出场时间不能早于入场时间");
        }
        if (minutes <= FREE_MINUTES) {
            return BigDecimal.ZERO.setScale(2, RoundingMode.HALF_UP);
        }

        // 不足 1 小时按 1 小时计
        long hours = (minutes + 59) / 60;
        long fullDays = hours / 24;
        long restHours = hours % 24;

        BigDecimal fee = rule.getDailyCap().multiply(BigDecimal.valueOf(fullDays));
        if (restHours > 0) {
            BigDecimal part;
            if (restHours == 1) {
                part = rule.getFirstHour();
            } else {
                part = rule.getFirstHour().add(
                        rule.getPerHour().multiply(BigDecimal.valueOf(restHours - 1)));
            }
            // 不足 24 小时的部分同样受单日封顶约束
            fee = fee.add(part.min(rule.getDailyCap()));
        }
        return fee.setScale(2, RoundingMode.HALF_UP);
    }
}
