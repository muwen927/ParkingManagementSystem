package com.parking.ui;

import com.parking.entity.ParkingSpace;
import com.parking.service.SpaceService;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.ListSelectionModel;
import javax.swing.table.DefaultTableModel;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import java.util.List;

/**
 * 车位管理面板：车位列表浏览、新增、修改、删除与状态筛选。
 */
public class SpacePanel extends JPanel {

    private static final String[] COLUMNS = {"车位号", "所在区域", "车位类型", "状态"};

    private final MainFrame mainFrame;
    private final SpaceService spaceService = new SpaceService();
    private final DefaultTableModel model = new DefaultTableModel(COLUMNS, 0) {
        @Override
        public boolean isCellEditable(int row, int column) {
            return false;
        }
    };
    private final JTable table = new JTable(model);
    private final JComboBox<String> filterBox = new JComboBox<>(new String[]{"全部", "空闲", "占用", "禁用"});

    private final JTextField noField = UiUtil.field(8);
    private final JTextField areaField = UiUtil.field(8);
    private final JComboBox<String> typeBox = new JComboBox<>(new String[]{"普通车位", "充电车位", "无障碍车位"});
    private final JComboBox<String> statusBox = new JComboBox<>(new String[]{"空闲", "占用", "禁用"});

    public SpacePanel(MainFrame frame) {
        this.mainFrame = frame;
        buildUi();
        reload();
    }

    private void buildUi() {
        setLayout(new BorderLayout(0, 12));
        setBackground(UiUtil.BG);
        setBorder(BorderFactory.createEmptyBorder(20, 30, 20, 30));

        // 顶部：标题 + 筛选
        JPanel top = new JPanel(new BorderLayout());
        top.setOpaque(false);
        JLabel heading = new JLabel("车位管理");
        heading.setFont(new Font("Microsoft YaHei", Font.BOLD, 20));
        heading.setForeground(UiUtil.THEME_DARK);
        top.add(heading, BorderLayout.WEST);
        JPanel filter = new JPanel(new FlowLayout(FlowLayout.RIGHT, 8, 0));
        filter.setOpaque(false);
        filter.add(new JLabel("状态筛选："));
        filter.add(filterBox);
        JButton queryBtn = new JButton("查询");
        filter.add(queryBtn);
        top.add(filter, BorderLayout.EAST);
        add(top, BorderLayout.NORTH);

        // 中部表格
        table.setRowHeight(30);
        table.setSelectionMode(ListSelectionModel.SINGLE_SELECTION);
        table.setGridColor(new Color(225, 228, 233));
        JScrollPane scroll = new JScrollPane(table);
        scroll.setBorder(BorderFactory.createLineBorder(new Color(220, 226, 235)));
        add(scroll, BorderLayout.CENTER);

        // 底部编辑表单
        JPanel bottom = new JPanel(new GridBagLayout());
        bottom.setBackground(Color.WHITE);
        bottom.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(new Color(220, 226, 235)),
                BorderFactory.createEmptyBorder(14, 24, 14, 24)));
        GridBagConstraints gc = new GridBagConstraints();
        gc.insets = new Insets(6, 8, 6, 8);
        gc.fill = GridBagConstraints.HORIZONTAL;

        gc.gridx = 0; gc.gridy = 0;
        bottom.add(new JLabel("车位号："), gc);
        gc.gridx = 1;
        bottom.add(noField, gc);
        gc.gridx = 2;
        bottom.add(new JLabel("区域："), gc);
        gc.gridx = 3;
        bottom.add(areaField, gc);
        gc.gridx = 4;
        bottom.add(new JLabel("类型："), gc);
        gc.gridx = 5;
        bottom.add(typeBox, gc);
        gc.gridx = 6;
        bottom.add(new JLabel("状态："), gc);
        gc.gridx = 7;
        bottom.add(statusBox, gc);

        JPanel buttons = new JPanel(new FlowLayout(FlowLayout.CENTER, 12, 0));
        buttons.setBackground(Color.WHITE);
        JButton addBtn = UiUtil.primaryButton("新增车位");
        JButton editBtn = new JButton("保存修改");
        JButton delBtn = new JButton("删除车位");
        buttons.add(addBtn);
        buttons.add(editBtn);
        buttons.add(delBtn);
        gc.gridx = 0; gc.gridy = 1; gc.gridwidth = 8;
        gc.fill = GridBagConstraints.CENTER;
        bottom.add(buttons, gc);
        add(bottom, BorderLayout.SOUTH);

        queryBtn.addActionListener(e -> reload());
        filterBox.addActionListener(e -> reload());
        table.getSelectionModel().addListSelectionListener(e -> fillForm());
        addBtn.addActionListener(e -> doAdd());
        editBtn.addActionListener(e -> doEdit());
        delBtn.addActionListener(e -> doDelete());
    }

    /** 按筛选条件重新加载表格 */
    private void reload() {
        String status = String.valueOf(filterBox.getSelectedItem());
        List<ParkingSpace> list = spaceService.list("全部".equals(status) ? null : status);
        model.setRowCount(0);
        for (ParkingSpace space : list) {
            model.addRow(new Object[]{space.getSpaceNo(), space.getArea(),
                    space.getSpaceType(), space.getStatus()});
        }
    }

    /** 选中行回填表单 */
    private void fillForm() {
        int row = table.getSelectedRow();
        if (row < 0) {
            return;
        }
        noField.setText(String.valueOf(model.getValueAt(row, 0)));
        areaField.setText(String.valueOf(model.getValueAt(row, 1)));
        typeBox.setSelectedItem(String.valueOf(model.getValueAt(row, 2)));
        statusBox.setSelectedItem(String.valueOf(model.getValueAt(row, 3)));
    }

    /** 由表格行取得车位对象（含数据库主键） */
    private ParkingSpace selectedSpace() {
        int row = table.getSelectedRow();
        if (row < 0) {
            return null;
        }
        String spaceNo = String.valueOf(model.getValueAt(row, 0));
        for (ParkingSpace space : spaceService.list(null)) {
            if (space.getSpaceNo().equals(spaceNo)) {
                return space;
            }
        }
        return null;
    }

    private void doAdd() {
        ParkingSpace space = new ParkingSpace();
        space.setSpaceNo(noField.getText());
        space.setArea(areaField.getText());
        space.setSpaceType(String.valueOf(typeBox.getSelectedItem()));
        String error = spaceService.add(space);
        if (error != null) {
            JOptionPane.showMessageDialog(this, error, "新增失败", JOptionPane.WARNING_MESSAGE);
            return;
        }
        JOptionPane.showMessageDialog(this, "车位 " + space.getSpaceNo() + " 新增成功。",
                "提示", JOptionPane.INFORMATION_MESSAGE);
        afterChange();
    }

    private void doEdit() {
        ParkingSpace space = selectedSpace();
        if (space == null) {
            JOptionPane.showMessageDialog(this, "请先在列表中选择要修改的车位！", "提示",
                    JOptionPane.WARNING_MESSAGE);
            return;
        }
        space.setArea(areaField.getText());
        space.setSpaceType(String.valueOf(typeBox.getSelectedItem()));
        space.setStatus(String.valueOf(statusBox.getSelectedItem()));
        String error = spaceService.update(space);
        if (error != null) {
            JOptionPane.showMessageDialog(this, error, "修改失败", JOptionPane.WARNING_MESSAGE);
            return;
        }
        JOptionPane.showMessageDialog(this, "车位 " + space.getSpaceNo() + " 修改成功。", "提示",
                JOptionPane.INFORMATION_MESSAGE);
        afterChange();
    }

    private void doDelete() {
        ParkingSpace space = selectedSpace();
        if (space == null) {
            JOptionPane.showMessageDialog(this, "请先在列表中选择要删除的车位！", "提示",
                    JOptionPane.WARNING_MESSAGE);
            return;
        }
        int choice = JOptionPane.showConfirmDialog(this, "确定删除车位 " + space.getSpaceNo() + " 吗？",
                "删除确认", JOptionPane.YES_NO_OPTION);
        if (choice != JOptionPane.YES_OPTION) {
            return;
        }
        String error = spaceService.delete(space);
        if (error != null) {
            JOptionPane.showMessageDialog(this, error, "删除失败", JOptionPane.WARNING_MESSAGE);
            return;
        }
        JOptionPane.showMessageDialog(this, "车位 " + space.getSpaceNo() + " 已删除。", "提示",
                JOptionPane.INFORMATION_MESSAGE);
        afterChange();
    }

    /** 数据变化后的统一刷新 */
    private void afterChange() {
        noField.setText("");
        areaField.setText("");
        reload();
        mainFrame.refreshStatus();
    }
}
