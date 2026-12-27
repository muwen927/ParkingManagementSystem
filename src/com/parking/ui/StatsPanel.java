package com.parking.ui;

import com.parking.entity.ParkingSpace;
import com.parking.entity.VehicleRecord;
import com.parking.service.RecordService;
import com.parking.service.SpaceService;
import com.parking.util.DateUtil;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.table.DefaultTableModel;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.GridLayout;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

/**
 * 收入统计面板：当日/本月收入、车位使用率与当日出场明细。
 */
public class StatsPanel extends JPanel {

    private static final String[] COLUMNS =
            {"车牌号", "车位号", "车辆类型", "入场时间", "出场时间", "费用/元", "支付方式"};

    private final RecordService recordService = new RecordService();
    private final SpaceService spaceService = new SpaceService();
    private final JTextField dayField = new JTextField(10);
    private final JLabel todayIncome = card();
    private final JLabel monthIncome = card();
    private final JLabel inParking = card();
    private final JLabel usageRate = card();
    private final DefaultTableModel model = new DefaultTableModel(COLUMNS, 0) {
        @Override
        public boolean isCellEditable(int row, int column) {
            return false;
        }
    };
    private final JTable table = new JTable(model);

    public StatsPanel(MainFrame frame) {
        buildUi();
        refresh();
    }

    private JLabel card() {
        JLabel label = new JLabel("—", JLabel.CENTER);
        label.setOpaque(true);
        label.setBackground(Color.WHITE);
        label.setForeground(UiUtil.THEME_DARK);
        label.setFont(new Font("Microsoft YaHei", Font.BOLD, 18));
        label.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(new Color(210, 220, 235)),
                BorderFactory.createEmptyBorder(18, 8, 18, 8)));
        return label;
    }

    private void buildUi() {
        setLayout(new BorderLayout(0, 14));
        setBackground(UiUtil.BG);
        setBorder(BorderFactory.createEmptyBorder(20, 30, 20, 30));

        JPanel top = new JPanel(new BorderLayout());
        top.setOpaque(false);
        JLabel heading = new JLabel("收入统计");
        heading.setFont(new Font("Microsoft YaHei", Font.BOLD, 20));
        heading.setForeground(UiUtil.THEME_DARK);
        top.add(heading, BorderLayout.WEST);

        JPanel query = new JPanel();
        query.setOpaque(false);
        query.add(new JLabel("统计日期："));
        dayField.setText(DateUtil.DAY.format(LocalDate.now()));
        query.add(dayField);
        JButton btn = UiUtil.primaryButton("刷新统计");
        query.add(btn);
        top.add(query, BorderLayout.EAST);
        add(top, BorderLayout.NORTH);

        // 四个指标卡
        JPanel cards = new JPanel(new GridLayout(1, 4, 16, 0));
        cards.setOpaque(false);
        cards.setPreferredSize(new Dimension(100, 96));
        cards.add(todayIncome);
        cards.add(monthIncome);
        cards.add(inParking);
        cards.add(usageRate);
        add(cards, BorderLayout.NORTH);

        table.setRowHeight(28);
        table.setGridColor(new Color(225, 228, 233));
        JScrollPane scroll = new JScrollPane(table);
        scroll.setBorder(BorderFactory.createLineBorder(new Color(220, 226, 235)));

        JPanel center = new JPanel(new BorderLayout(0, 14));
        center.setOpaque(false);
        center.add(cards, BorderLayout.NORTH);
        center.add(scroll, BorderLayout.CENTER);
        add(center, BorderLayout.CENTER);

        btn.addActionListener(e -> refresh());
    }

    /** 重新计算统计指标与明细 */
    private void refresh() {
        LocalDate day;
        try {
            day = LocalDate.parse(dayField.getText().trim(), DateUtil.DAY);
        } catch (RuntimeException e) {
            dayField.setText(DateUtil.DAY.format(LocalDate.now()));
            day = LocalDate.now();
        }
        LocalDateTime dayTime = day.atStartOfDay();

        BigDecimal today = recordService.todayIncome(dayTime);
        BigDecimal month = recordService.monthIncome(dayTime);
        int inCount = recordService.inParkingCount();
        Map<String, Integer> stat = spaceService.statistics();
        int total = stat.get(ParkingSpace.FREE) + stat.get(ParkingSpace.BUSY) + stat.get(ParkingSpace.DISABLED);
        int busy = stat.get(ParkingSpace.BUSY);
        double rate = total == 0 ? 0 : busy * 100.0 / total;

        todayIncome.setText("<html>当日收入<br>" + today + " 元</html>");
        monthIncome.setText("<html>本月收入<br>" + month + " 元</html>");
        inParking.setText("<html>在场车辆<br>" + inCount + " 辆</html>");
        usageRate.setText(String.format("<html>车位使用率<br>%.1f%%（%d/%d）</html>", rate, busy, total));

        List<VehicleRecord> list = recordService.query(null, VehicleRecord.OUT,
                day.toString(), day.toString());
        model.setRowCount(0);
        for (VehicleRecord r : list) {
            model.addRow(new Object[]{r.getPlateNo(), r.getSpaceNo(), r.getVehicleType(),
                    DateUtil.format(r.getInTime()), DateUtil.format(r.getOutTime()),
                    r.getFee(), r.getPayMethod()});
        }
    }
}
