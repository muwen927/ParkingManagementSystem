package com.parking;

import com.parking.service.SpaceNoValidator;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** 车位号校验单元测试 */
class SpaceNoValidatorTest {

    @Test
    void 合法车位号通过校验() {
        assertTrue(SpaceNoValidator.isValid("A-01"));
        assertTrue(SpaceNoValidator.isValid("C-24"));
        assertTrue(SpaceNoValidator.isValid("b-12"));
        assertEquals("A-01", SpaceNoValidator.normalize(" a-01 "));
    }

    @Test
    void 非法车位号被拒绝() {
        assertFalse(SpaceNoValidator.isValid(null));
        assertFalse(SpaceNoValidator.isValid(""));
        assertFalse(SpaceNoValidator.isValid("A01"));   // 缺少分隔符
        assertFalse(SpaceNoValidator.isValid("A-1"));   // 只有一位数字
        assertFalse(SpaceNoValidator.isValid("A-123")); // 三位数字
        assertFalse(SpaceNoValidator.isValid("1-01"));  // 区域必须是字母
        assertNull(SpaceNoValidator.normalize("xxx"));
    }
}
