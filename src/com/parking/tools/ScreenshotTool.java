package com.parking.tools;

import com.parking.entity.SysUser;
import com.parking.ui.EntryPanel;
import com.parking.ui.LoginFrame;
import com.parking.ui.MainFrame;
import com.parking.ui.UiUtil;

import javax.imageio.ImageIO;
import javax.swing.JDialog;
import javax.swing.JOptionPane;
import javax.swing.SwingUtilities;
import java.awt.Graphics2D;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * 界面截图工具：按演示脚本依次打开各功能界面并保存截图，
 * 供课程设计报告“系统实现”章节使用。
 *
 * 注意：界面创建与操作放在事件调度线程（EDT）执行，
 * 等待与截图放在主线程执行，避免阻塞界面绘制。
 *
 * 用法：java -cp "out;lib/*" com.parking.tools.ScreenshotTool [输出目录]
 */
public final class ScreenshotTool {

    private static File outDir;

    private ScreenshotTool() {
    }

    public static void main(String[] args) throws Exception {
        UiUtil.applyGlobalFont();
        outDir = new File(args.length > 0 ? args[0] : "docs/screenshots");
        if (!outDir.exists()) {
            outDir.mkdirs();
        }

        // 1. 登录界面
        LoginFrame[] loginRef = new LoginFrame[1];
        onEdt(() -> {
            LoginFrame login = new LoginFrame();
            login.setVisible(true);
            loginRef[0] = login;
        });
        sleep(1200);
        capture(loginRef[0], "1-登录界面.png");
        onEdt(() -> loginRef[0].dispose());
        sleep(400);

        // 2. 主界面
        MainFrame[] mainRef = new MainFrame[1];
        SysUser user = new SysUser(1, "houyj", "123456", "侯宇建", "管理员");
        onEdt(() -> {
            MainFrame frame = new MainFrame(user);
            frame.setAlwaysOnTop(true);
            frame.setVisible(true);
            mainRef[0] = frame;
        });
        sleep(2500);
        capture(mainRef[0], "2-系统主界面.png");

        // 3. 车辆进场登记（表单填写示例数据）
        onEdt(() -> {
            mainRef[0].selectTab(0);
            mainRef[0].getEntryPanel().demoFill();
        });
        sleep(1600);
        capture(mainRef[0], "3-车辆进场登记.png");

        // 4. 登记成功提示对话框
        JDialog[] dlgRef = new JDialog[1];
        onEdt(() -> {
            JOptionPane pane = new JOptionPane(
                    "车辆 陕A99999 已入场，分配车位 A-03。",
                    JOptionPane.INFORMATION_MESSAGE);
            JDialog dialog = pane.createDialog(mainRef[0], "登记成功");
            dialog.setModal(false);
            dialog.setVisible(true);
            dlgRef[0] = dialog;
        });
        sleep(1600);
        capture(dlgRef[0], "4-登记成功提示.png");
        onEdt(() -> dlgRef[0].dispose());
        sleep(400);

        // 5. 车辆出场结算（已查询在场车辆并显示费用）
        onEdt(() -> {
            mainRef[0].selectTab(1);
            mainRef[0].getExitPanel().demoPreview("陕A12345");
        });
        sleep(1600);
        capture(mainRef[0], "5-车辆出场结算.png");

        // 6. 车位管理
        onEdt(() -> mainRef[0].selectTab(2));
        sleep(1600);
        capture(mainRef[0], "6-车位管理.png");

        // 7. 记录查询
        onEdt(() -> mainRef[0].selectTab(3));
        sleep(1600);
        capture(mainRef[0], "7-记录查询.png");

        // 8. 收入统计
        onEdt(() -> mainRef[0].selectTab(4));
        sleep(1600);
        capture(mainRef[0], "8-收入统计.png");

        onEdt(() -> mainRef[0].dispose());
        System.exit(0);
    }

    /** 在事件调度线程上执行 UI 操作，并强制把绘图缓冲刷到屏幕 */
    private static void onEdt(Runnable action) throws Exception {
        SwingUtilities.invokeAndWait(() -> {
            action.run();
            java.awt.Toolkit.getDefaultToolkit().sync();
        });
    }

    /**
     * 把窗口内容离屏渲染为图片并保存。
     * 直接把 rootPane 绘制到内存图像，不依赖屏幕合成时机，结果稳定。
     */
    private static void capture(java.awt.Window window, String name) throws Exception {
        BufferedImage[] holder = new BufferedImage[1];
        onEdt(() -> {
            java.awt.Component target;
            if (window instanceof javax.swing.JFrame) {
                target = ((javax.swing.JFrame) window).getRootPane();
            } else if (window instanceof JDialog) {
                target = ((JDialog) window).getRootPane();
            } else {
                target = window;
            }
            BufferedImage image = new BufferedImage(
                    Math.max(target.getWidth(), 1), Math.max(target.getHeight(), 1),
                    BufferedImage.TYPE_INT_RGB);
            Graphics2D g = image.createGraphics();
            try {
                target.paint(g);
            } finally {
                g.dispose();
            }
            holder[0] = image;
        });
        File file = new File(outDir, name);
        ImageIO.write(holder[0], "png", file);
        System.out.println("已保存截图：" + file.getName());
    }

    private static void sleep(long millis) {
        try {
            Thread.sleep(millis);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
