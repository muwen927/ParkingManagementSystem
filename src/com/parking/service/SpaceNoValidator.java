package com.parking.service;

import java.util.regex.Pattern;

/**
 * 车位号校验器：区域字母 - 两位数字，例如 A-01、B-12。
 */
public final class SpaceNoValidator {

    private static final Pattern SPACE_NO = Pattern.compile("^[A-Z]-\\d{2}$");

    private SpaceNoValidator() {
    }

    /** 车位号格式是否合法 */
    public static boolean isValid(String spaceNo) {
        if (spaceNo == null) {
            return false;
        }
        return SPACE_NO.matcher(spaceNo.trim().toUpperCase()).matches();
    }

    /** 返回标准化车位号，非法返回 null */
    public static String normalize(String spaceNo) {
        if (!isValid(spaceNo)) {
            return null;
        }
        return spaceNo.trim().toUpperCase();
    }
}
