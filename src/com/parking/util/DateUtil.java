package com.parking.util;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;

/**
 * 日期时间工具类：统一系统内的时间格式与解析。
 */
public final class DateUtil {

    /** 系统统一显示格式：yyyy-MM-dd HH:mm:ss */
    public static final DateTimeFormatter FULL = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");

    /** 日期格式：yyyy-MM-dd */
    public static final DateTimeFormatter DAY = DateTimeFormatter.ofPattern("yyyy-MM-dd");

    private DateUtil() {
    }

    /** 把时间格式化为标准字符串 */
    public static String format(LocalDateTime time) {
        return time == null ? "" : FULL.format(time);
    }

    /** 把标准字符串解析为时间，格式非法返回 null */
    public static LocalDateTime parse(String text) {
        if (text == null || text.trim().isEmpty()) {
            return null;
        }
        try {
            return LocalDateTime.parse(text.trim(), FULL);
        } catch (RuntimeException e) {
            return null;
        }
    }

    /** 计算两个时间之间相差的分钟数 */
    public static long minutesBetween(LocalDateTime start, LocalDateTime end) {
        return ChronoUnit.MINUTES.between(start, end);
    }
}
