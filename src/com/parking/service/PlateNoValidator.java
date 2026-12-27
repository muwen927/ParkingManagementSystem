package com.parking.service;

import java.util.regex.Pattern;

/**
 * 车牌号校验器：省级简称汉字 + 发牌机关代号字母 + 5~6 位序号。
 * 示例：陕A12345、陕BK6789。
 */
public final class PlateNoValidator {

    private static final Pattern PLATE = Pattern.compile(
            "^[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼]"
                    + "[A-Z][A-Z0-9]{5,6}$");

    private PlateNoValidator() {
    }

    /** 车牌号格式是否合法（忽略前后空格与小写字母） */
    public static boolean isValid(String plateNo) {
        if (plateNo == null) {
            return false;
        }
        return PLATE.matcher(plateNo.trim().toUpperCase()).matches();
    }

    /** 返回标准化车牌号（去空格、转大写），非法返回 null */
    public static String normalize(String plateNo) {
        if (!isValid(plateNo)) {
            return null;
        }
        return plateNo.trim().toUpperCase();
    }
}
