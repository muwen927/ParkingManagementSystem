package com.parking.ui;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JLabel;
import javax.swing.JTextField;
import javax.swing.UIManager;
import java.awt.Color;
import java.awt.Component;
import java.awt.Font;

/** 界面公共工具：统一字体与组件样式 */
public final class UiUtil {

    /** 主题色 */
    public static final Color THEME = new Color(32, 96, 160);
    public static final Color THEME_DARK = new Color(22, 70, 120);
    public static final Color BG = new Color(244, 246, 250);

    private UiUtil() {
    }

    /** 全局字体：微软雅黑 */
    public static void applyGlobalFont() {
        Font font = new Font("Microsoft YaHei", Font.PLAIN, 14);
        UIManager.put("Label.font", font);
        UIManager.put("Button.font", font);
        UIManager.put("TextField.font", font);
        UIManager.put("PasswordField.font", font);
        UIManager.put("ComboBox.font", font);
        UIManager.put("Table.font", font);
        UIManager.put("TableHeader.font", font.deriveFont(Font.BOLD));
        UIManager.put("TabbedPane.font", font);
        UIManager.put("OptionPane.font", font);
    }

    /** 创建标准表单标签 */
    public static JLabel label(String text) {
        return new JLabel(text);
    }

    /** 创建标准输入框 */
    public static JTextField field(int columns) {
        JTextField field = new JTextField(columns);
        field.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(new Color(190, 196, 205)),
                BorderFactory.createEmptyBorder(4, 6, 4, 6)));
        return field;
    }

    /** 创建主按钮 */
    public static JButton primaryButton(String text) {
        JButton button = new JButton(text);
        button.setBackground(THEME);
        button.setForeground(Color.WHITE);
        button.setFocusPainted(false);
        button.setOpaque(true);
        return button;
    }

    /** 在容器顶部显示提示文字 */
    public static JLabel tip(String text) {
        JLabel label = new JLabel(text);
        label.setForeground(new Color(150, 60, 40));
        return label;
    }

    /** 统一设置组件外边距 */
    public static void pad(Component component, int top, int left, int bottom, int right) {
        if (component instanceof javax.swing.JComponent) {
            ((javax.swing.JComponent) component).setBorder(
                    BorderFactory.createEmptyBorder(top, left, bottom, right));
        }
    }
}
