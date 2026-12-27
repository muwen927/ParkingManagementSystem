package com.parking;

import com.parking.entity.FeeRule;
import com.parking.service.FeeCalculator;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.time.LocalDateTime;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

/**
 * 停车费计算单元测试：覆盖正常、边界与异常流程。
 */
class FeeCalculatorTest {

    /** 小型车：首小时 3 元，续时每小时 2 元，24 小时封顶 25 元 */
    private static final FeeRule SMALL = new FeeRule("小型车",
            new BigDecimal("3.00"), new BigDecimal("2.00"), new BigDecimal("25.00"));

    private static final LocalDateTime BASE = LocalDateTime.of(2026, 1, 1, 8, 0, 0);

    private void assertFee(String expected, LocalDateTime out) {
        BigDecimal actual = FeeCalculator.calculate(BASE, out, SMALL);
        assertEquals(0, new BigDecimal(expected).compareTo(actual),
                "期望 " + expected + "，实际 " + actual);
    }

    @Test
    void 停放15分钟以内免费() {
        assertFee("0.00", BASE.plusMinutes(15));
        assertFee("0.00", BASE.plusMinutes(3));
    }

    @Test
    void 第16分钟按首小时计费() {
        assertFee("3.00", BASE.plusMinutes(16));
    }

    @Test
    void 整1小时按首小时计费() {
        assertFee("3.00", BASE.plusHours(1));
    }

    @Test
    void 两小时十分钟计为3小时() {
        // 130 分钟向上取整为 3 小时：3 + 2 × 2 = 7 元
        assertFee("7.00", BASE.plusMinutes(130));
    }

    @Test
    void 恰好24小时按封顶价() {
        assertFee("25.00", BASE.plusHours(24));
    }

    @Test
    void 超过24小时按封顶价加续时() {
        // 25 小时：25 + 3 = 28 元
        assertFee("28.00", BASE.plusHours(25));
        // 49 小时：25 × 2 + 3 = 53 元
        assertFee("53.00", BASE.plusHours(49));
    }

    @Test
    void 大型车按对应标准计费() {
        FeeRule large = new FeeRule("大型车",
                new BigDecimal("6.00"), new BigDecimal("4.00"), new BigDecimal("50.00"));
        // 3 小时：6 + 4 × 2 = 14 元
        BigDecimal fee = FeeCalculator.calculate(BASE, BASE.plusHours(3), large);
        assertEquals(0, new BigDecimal("14.00").compareTo(fee));
    }

    @Test
    void 出场时间早于入场时间抛出异常() {
        assertThrows(IllegalArgumentException.class,
                () -> FeeCalculator.calculate(BASE, BASE.minusMinutes(10), SMALL));
    }

    @Test
    void 空参数抛出异常() {
        assertThrows(IllegalArgumentException.class,
                () -> FeeCalculator.calculate(null, BASE, SMALL));
        assertThrows(IllegalArgumentException.class,
                () -> FeeCalculator.calculate(BASE, null, SMALL));
        assertThrows(IllegalArgumentException.class,
                () -> FeeCalculator.calculate(BASE, BASE.plusHours(1), null));
    }
}
