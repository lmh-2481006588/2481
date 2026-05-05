
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon
import numpy as np

fig, ax = plt.subplots(1, 1, figsize=(18, 14))
ax.set_xlim(0, 18)
ax.set_ylim(0, 14)
ax.axis('off')

# 颜色
color_start = '#4CAF50'
color_decision = '#FF9800'
color_process = '#2196F3'
color_action = '#9C27B0'
color_end = '#F44336'

# 标题
ax.text(9, 13.5, '动态联锁控制策略流程图', fontsize=20, fontweight='bold', ha='center', va='center')
ax.text(9, 13.0, 'Dynamic Interlocking Control Strategy Flowchart', fontsize=12, ha='center', va='center', style='italic', color='gray')

# 定义绘制函数
def draw_rounded_box(ax, x, y, w, h, text, facecolor, edgecolor, fontsize=10, text_color='white'):
    box = FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.1", 
                         facecolor=facecolor, edgecolor=edgecolor, linewidth=2.5)
    ax.add_patch(box)
    ax.text(x, y, text, fontsize=fontsize, ha='center', va='center', 
            fontweight='bold', color=text_color, wrap=True)
    return box

def draw_diamond(ax, x, y, size, text, facecolor, edgecolor, fontsize=9):
    diamond = Polygon([(x, y+size), (x+size*1.2, y), (x, y-size), (x-size*1.2, y)], 
                      facecolor=facecolor, edgecolor=edgecolor, linewidth=2.5)
    ax.add_patch(diamond)
    ax.text(x, y, text, fontsize=fontsize, ha='center', va='center', 
            fontweight='bold', color='white', wrap=True)

def draw_arrow(ax, start, end, color='black', lw=2):
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(arrowstyle='->', color=color, lw=lw))

# ==================== 主流程 ====================
# 开始
draw_rounded_box(ax, 9, 12.2, 2.5, 0.7, '系统启动\n初始化', color_start, '#2E7D32', 11)

# 传感器数据采集
draw_rounded_box(ax, 9, 11.0, 3.5, 0.8, '传感器数据采集\npH / NH₃-N / TDS / DO / 流量', 
                 '#607D8B', '#37474F', 10)
draw_arrow(ax, (9, 11.85), (9, 11.45))

# 数据预处理
draw_rounded_box(ax, 9, 9.8, 3.0, 0.7, '数据预处理\n滤波 / 异常值剔除 / 单位换算', 
                 '#607D8B', '#37474F', 10)
draw_arrow(ax, (9, 10.6), (9, 10.15))

# 判断1：水质是否异常？
draw_diamond(ax, 9, 8.6, 0.6, '水质参数\n是否异常?', color_decision, '#E65100', 9)
draw_arrow(ax, (9, 9.45), (9, 9.25))

# 分支1：正常
ax.text(6.5, 8.6, '正常', fontsize=10, ha='center', va='center', color='#2E7D32', fontweight='bold')
draw_arrow(ax, (7.8, 8.6), (6.2, 8.6), color='#2E7D32', lw=2.5)

# 维持当前运行参数
draw_rounded_box(ax, 4.5, 8.6, 2.8, 0.7, '维持当前运行参数\n继续监测', '#8BC34A', '#558B2F', 10)

# 分支2：异常
ax.text(11.5, 8.6, '异常', fontsize=10, ha='center', va='center', color='#D32F2F', fontweight='bold')
draw_arrow(ax, (10.2, 8.6), (11.8, 8.6), color='#D32F2F', lw=2.5)

# 判断2：异常类型？
draw_diamond(ax, 13, 8.6, 0.6, '异常类型\n判断', color_decision, '#E65100', 9)
draw_arrow(ax, (11.8, 8.6), (12.2, 8.6), color='#D32F2F', lw=2.5)

# 异常类型分支
# 类型A：高氨氮
draw_arrow(ax, (13, 7.95), (13, 7.2), color='#D32F2F', lw=2)
ax.text(13.5, 7.6, '高氨氮\n>450mg/L', fontsize=9, ha='left', va='center', color='#D32F2F')
draw_rounded_box(ax, 13, 6.5, 3.0, 0.8, '策略A：强化硝化\n• MBBR曝气量↑20%\n• 污泥回流比R: 0.8→1.2\n• 碱度补充(NaHCO₃)', 
                 color_action, '#6A1B9A', 9)

# 类型B：高COD
draw_arrow(ax, (14.2, 8.6), (15.5, 8.6), color='#D32F2F', lw=2)
ax.text(15.5, 9.0, '高COD\n>3200mg/L', fontsize=9, ha='center', va='bottom', color='#D32F2F')
draw_arrow(ax, (15.5, 8.6), (15.5, 7.2), color='#D32F2F', lw=2)
draw_rounded_box(ax, 15.5, 6.5, 2.8, 0.8, '策略B：强化厌氧\n• UASB容积负荷↑至1.8\n• 温度维持35±2℃\n• 营养盐比例调节', 
                 color_action, '#6A1B9A', 9)

# 类型C：高TDS/高硅氟
draw_arrow(ax, (13, 9.25), (13, 10.0), color='#D32F2F', lw=2)
ax.text(13.5, 9.6, '高TDS/硅氟\n>4500mg/L', fontsize=9, ha='left', va='center', color='#D32F2F')
draw_arrow(ax, (13, 10.0), (15.5, 10.0), color='#D32F2F', lw=2)
draw_arrow(ax, (15.5, 10.0), (15.5, 7.2), color='#D32F2F', lw=2)
draw_rounded_box(ax, 15.5, 6.5, 2.8, 0.8, '策略C：强化预处理\n• PAC/PAM投加量↑15%\n• 混凝pH调至8.5-9.0\n• 沉淀时间延长至2h', 
                 color_action, '#6A1B9A', 9)

# 类型D：低DO
draw_arrow(ax, (11.8, 8.6), (11.8, 10.0), color='#D32F2F', lw=2)
ax.text(11.3, 9.6, '低DO\n<2mg/L', fontsize=9, ha='right', va='center', color='#D32F2F')
draw_arrow(ax, (11.8, 10.0), (9, 10.0), color='#D32F2F', lw=2)
# 合并到曝气调节

# ==================== 执行与反馈 ====================
# 执行机构动作
draw_rounded_box(ax, 9, 5.0, 3.5, 0.9, '执行机构动作\n变频器调节 / 计量泵变频 / 电动阀开关', 
                 color_process, '#0D47A1', 10)

# 从各策略汇聚到执行
draw_arrow(ax, (13, 6.1), (13, 5.5), color='#6A1B9A', lw=2)
draw_arrow(ax, (13, 5.5), (10.75, 5.5), color='#6A1B9A', lw=2)

# 等待响应时间
draw_rounded_box(ax, 9, 3.8, 2.8, 0.7, '等待响应\n延时5min', '#FF9800', '#E65100', 10)
draw_arrow(ax, (9, 4.55), (9, 4.15))

# 判断3：是否达标？
draw_diamond(ax, 9, 2.8, 0.6, '出水是否\n达标?', color_decision, '#E65100', 9)
draw_arrow(ax, (9, 3.45), (9, 3.45))

# 达标：记录数据，返回监测
ax.text(6.5, 2.8, '达标', fontsize=10, ha='center', va='center', color='#2E7D32', fontweight='bold')
draw_arrow(ax, (7.8, 2.8), (5.5, 2.8), color='#2E7D32', lw=2.5)
draw_rounded_box(ax, 3.5, 2.8, 2.5, 0.7, '记录运行数据\n生成报表', '#8BC34A', '#558B2F', 10)
draw_arrow(ax, (3.5, 3.15), (3.5, 11.0), color='#558B2F', lw=2, linestyle='--')
ax.text(2.8, 7, '返回循环监测', fontsize=9, ha='center', va='center', color='#558B2F', style='italic', rotation=90)

# 未达标：报警
draw_arrow(ax, (10.2, 2.8), (12, 2.8), color='#D32F2F', lw=2.5)
ax.text(11.1, 2.5, '未达标', fontsize=10, ha='center', va='center', color='#D32F2F', fontweight='bold')
draw_rounded_box(ax, 13.5, 2.8, 3.0, 0.7, '二级报警\n人工介入 / 紧急停机', color_end, '#B71C1C', 10)

# 未达标分支：继续调节
draw_arrow(ax, (13.5, 2.8), (15, 2.8), color='#B71C1C', lw=2)
draw_arrow(ax, (15, 2.8), (15, 5.0), color='#B71C1C', lw=2)
draw_arrow(ax, (15, 5.0), (10.75, 5.0), color='#B71C1C', lw=2)
ax.text(15.5, 3.9, '二次调节', fontsize=9, ha='left', va='center', color='#B71C1C', style='italic')

# ==================== 图例 ====================
legend_y = 1.2
legend_items = [
    {'color': color_start, 'text': '开始/初始化'},
    {'color': '#607D8B', 'text': '数据采集/处理'},
    {'color': color_decision, 'text': '条件判断'},
    {'color': color_action, 'text': '控制策略'},
    {'color': color_process, 'text': '执行动作'},
    {'color': '#8BC34A', 'text': '正常流程'},
    {'color': color_end, 'text': '报警/异常'},
]

for i, item in enumerate(legend_items):
    x = 1.8 + i * 2.3
    box = FancyBboxPatch((x-0.3, legend_y-0.25), 0.6, 0.5, boxstyle="round,pad=0.05", 
                         facecolor=item['color'], edgecolor='black', linewidth=1)
    ax.add_patch(box)
    ax.text(x+0.5, legend_y, item['text'], fontsize=9, ha='left', va='center')

# 底部说明
ax.text(9, 0.4, '注：本控制策略基于Siemens S7-1200 PLC实现，采用PID算法进行连续调节，采样周期设为30s，控制周期设为5min',
        fontsize=10, ha='center', va='center', style='italic', color='#555555')

plt.tight_layout()
plt.savefig('/mnt/agents/output/动态联锁控制策略流程图.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
plt.show()
print("动态联锁控制策略流程图已生成！")
