package com.parking;

import com.parking.service.PlateNoValidator;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** 车牌号校验单元测试 */
class PlateNoValidatorTest {

    @Test
    void 合法车牌通过校验() {
        assertTrue(PlateNoValidator.isValid("陕A12345"));
        assertTrue(PlateNoValidator.isValid("陕BK6789"));
        assertTrue(PlateNoValidator.isValid("京A00000"));
    }

    @Test
    void 小写字母自动转大写() {
        assertTrue(PlateNoValidator.isValid("陕a12345"));
        assertEquals("陕A12345", PlateNoValidator.normalize(" 陕a12345 "));
    }

    @Test
    void 非法车牌被拒绝() {
        assertFalse(PlateNoValidator.isValid(null));
        assertFalse(PlateNoValidator.isValid(""));
        assertFalse(PlateNoValidator.isValid("陕A123"));      // 序号过短
        assertFalse(PlateNoValidator.isValid("陕A1234567"));  // 序号过长
        assertFalse(PlateNoValidator.isValid("陕12345"));     // 缺少发牌机关字母
        assertFalse(PlateNoValidator.isValid("AB12345"));     // 缺少省份简称
        assertNull(PlateNoValidator.normalize("abc"));
    }
}
