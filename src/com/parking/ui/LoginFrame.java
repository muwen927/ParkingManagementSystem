package com.parking.ui;

import com.parking.entity.SysUser;
import com.parking.service.UserService;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JPasswordField;
import javax.swing.JTextField;
import javax.swing.SwingConstants;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;

/**
 * 登录窗体：校验用户名与密码后进入系统主界面。
 */
public class LoginFrame extends JFrame {

    private final JTextField usernameField = new JTextField(16);
    private final JPasswordField passwordField = new JPasswordField(16);
    private final UserService userService = new UserService();

    public LoginFrame() {
        setTitle("停车管理系统 — 用户登录");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(420, 320);
        setLocationRelativeTo(null);
        setResizable(false);
        buildUi();
    }

    private void buildUi() {
        // 顶部标题栏
        JPanel header = new JPanel(new BorderLayout());
        header.setBackground(UiUtil.THEME);
        header.setPreferredSize(new Dimension(420, 70));
        JLabel title = new JLabel("停车管理系统", SwingConstants.CENTER);
        title.setFont(new Font("Microsoft YaHei", Font.BOLD, 24));
        title.setForeground(Color.WHITE);
        header.add(title);
        add(header, BorderLayout.NORTH);

        // 中部表单
        JPanel form = new JPanel(new GridBagLayout());
        form.setBackground(Color.WHITE);
        form.setBorder(BorderFactory.createEmptyBorder(24, 40, 10, 40));
        GridBagConstraints gc = new GridBagConstraints();
        gc.insets = new Insets(10, 8, 10, 8);
        gc.fill = GridBagConstraints.HORIZONTAL;

        gc.gridx = 0; gc.gridy = 0;
        form.add(new JLabel("用户名："), gc);
        gc.gridx = 1;
        form.add(usernameField, gc);

        gc.gridx = 0; gc.gridy = 1;
        form.add(new JLabel("密  码："), gc);
        gc.gridx = 1;
        form.add(passwordField, gc);

        // 底部按钮
        JPanel buttons = new JPanel(new FlowLayout(FlowLayout.CENTER, 30, 12));
        buttons.setBackground(Color.WHITE);
        JButton loginBtn = UiUtil.primaryButton("登  录");
        JButton resetBtn = new JButton("清  空");
        buttons.add(loginBtn);
        buttons.add(resetBtn);

        JPanel center = new JPanel(new BorderLayout());
        center.setBackground(Color.WHITE);
        center.add(form, BorderLayout.NORTH);
        center.add(buttons, BorderLayout.CENTER);
        add(center, BorderLayout.CENTER);

        JLabel footer = new JLabel("西安思源学院 · Java 程序设计课程设计", SwingConstants.CENTER);
        footer.setOpaque(true);
        footer.setBackground(new Color(240, 242, 246));
        footer.setForeground(Color.GRAY);
        footer.setBorder(BorderFactory.createEmptyBorder(6, 0, 6, 0));
        add(footer, BorderLayout.SOUTH);

        loginBtn.addActionListener(e -> doLogin());
        resetBtn.addActionListener(e -> {
            usernameField.setText("");
            passwordField.setText("");
        });
        getRootPane().setDefaultButton(loginBtn);
    }

    /** 登录验证 */
    private void doLogin() {
        String username = usernameField.getText().trim();
        String password = new String(passwordField.getPassword());
        if (username.isEmpty() || password.isEmpty()) {
            JOptionPane.showMessageDialog(this, "请输入用户名和密码！", "提示",
                    JOptionPane.WARNING_MESSAGE);
            return;
        }
        SysUser user = userService.login(username, password);
        if (user == null) {
            JOptionPane.showMessageDialog(this, "用户名或密码错误，登录失败！", "登录失败",
                    JOptionPane.ERROR_MESSAGE);
            passwordField.setText("");
            return;
        }
        JOptionPane.showMessageDialog(this, "欢迎 " + user.getRealName()
                + "（" + user.getRole() + "）登录成功！", "登录成功",
                JOptionPane.INFORMATION_MESSAGE);
        new MainFrame(user).setVisible(true);
        dispose();
    }
}
