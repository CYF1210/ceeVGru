import matplotlib.pyplot as plt
import pandas as pd

# 读取数据

#CODE='SSE_Index'
CODE='SZSE'
FILE=CODE+'\\'+CODE+'_predict_output.csv'
df_predict_raw = pd.read_csv('C:\\Users\\CYF\\Desktop\\ceeVGru\\result\\'+FILE)

# 将 'date' 列转换为日期格式（如果尚未转换）
df_predict_raw['date'] = pd.to_datetime(df_predict_raw['date'])
df_predict_raw = df_predict_raw[df_predict_raw['date'] > '2024-11-20']
def plot_predictions(df_predict_raw, title='Actual vs Predicted '+CODE+'(2021-2024)'):
    """
    绘制实际值与预测值的对比图
    :param df_predict_raw: 包含实际值和预测值的 DataFrame
    :param title: 图表的标题
    """
    plt.figure(figsize=(12, 6))
    
    # 使用 'date' 列作为横轴
    plt.plot(df_predict_raw['date'], df_predict_raw['raw'], label='Actual', color='blue', linewidth=2)
    plt.plot(df_predict_raw['date'], df_predict_raw['predict'], label='Predicted', color='red', linestyle='--', linewidth=2)
    
    plt.title(title, fontsize=16)
    plt.xlabel('Date', fontsize=14)
    plt.ylabel('Value', fontsize=14)
    plt.legend(fontsize=12)
    plt.grid(True)
    
    # 自动调整日期显示格式
    plt.gcf().autofmt_xdate()
    
    plt.savefig(CODE+'Predicting Result.png', dpi=300, bbox_inches='tight')
    plt.show()

# 调用函数绘制图表
plot_predictions(df_predict_raw)