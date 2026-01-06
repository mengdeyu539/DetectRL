import json
import os
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from collections import defaultdict


def extract_model_name(filename):
    """
    从文件名中提取模型名称

    文件名格式: epoch_5_test_likelihood_result.json 或 original_test_likelihood_result.json
    提取: test_ 和 _result 之间的部分

    Args:
        filename: 文件名(不含扩展名)

    Returns:
        str: 模型名称
    """
    # 查找 test_ 的位置
    test_idx = filename.find('test_')
    if test_idx == -1:
        # 如果没有找到test_，返回原文件名
        return filename

    # 从test_之后开始
    after_test = filename[test_idx + 5:]  # 5 是 'test_' 的长度

    # 查找 _result 的位置
    result_idx = after_test.find('_result')
    if result_idx == -1:
        # 如果没有找到_result，返回test_之后的所有内容
        return after_test

    # 提取模型名称
    model_name = after_test[:result_idx]
    return model_name


def load_results_from_folders(base_dir, folder_names):
    """
    从多个文件夹中加载结果

    Args:
        base_dir: 基础目录
        folder_names: 文件夹名称列表

    Returns:
        dict: {folder_name: {model_name: metrics}}
    """
    all_results = {}

    for folder_name in folder_names:
        folder_path = Path(base_dir) / folder_name

        if not folder_path.exists():
            print(f"⚠ Warning: Folder {folder_path} does not exist, skipping...")
            continue

        folder_results = {}
        json_files = list(folder_path.glob('*.json'))

        if not json_files:
            print(f"⚠ Warning: No JSON files found in {folder_path}")
            continue

        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                # 从文件名中提取模型名称
                model_name = extract_model_name(json_file.stem)
                folder_results[model_name] = data

            except Exception as e:
                print(f"❌ Error loading {json_file}: {str(e)}")

        all_results[folder_name] = folder_results
        print(f"✓ Loaded {len(folder_results)} results from {folder_name}")

    return all_results


def plot_comparison_lines(all_results, metric_key, metric_name, save_path):
    """
    绘制对比折线图

    Args:
        all_results: {folder_name: {model_name: metrics}}
        metric_key: 要绘制的指标键名 ('roc_auc' 或 'f1')
        metric_name: 指标显示名称
        save_path: 保存路径
    """
    # 配置样式
    plt.figure(figsize=(16, 10))
    plt.style.use('seaborn-v0_8-whitegrid')

    # 设置全局字体大小和粗细
    plt.rcParams['font.size'] = 14
    plt.rcParams['font.weight'] = 'bold'
    plt.rcParams['axes.labelweight'] = 'bold'
    plt.rcParams['axes.titleweight'] = 'bold'

    # 定义更鲜明的颜色和标记样式
    styles = {
        'original': {
            'color': '#1E88E5',  # 鲜艳的蓝色
            'marker': 'o',
            'linestyle': '-',
            'linewidth': 3.5,
            'markersize': 12,
            'label': 'Original (No Attack)',
            'offset': -15  # 向上偏移
        },
        'data-adv1': {
            'color': '#E53935',  # 鲜艳的红色
            'marker': 's',
            'linestyle': '--',
            'linewidth': 3.5,
            'markersize': 12,
            'label': 'Adv Weight = 1',
            'offset': 15  # 轻微向上
        },
        'data-adv3': {
            'color': '#FB8C00',  # 鲜艳的橙色
            'marker': '^',
            'linestyle': '-.',
            'linewidth': 3.5,
            'markersize': 12,
            'label': 'Adv Weight = 3',
            'offset': -10  # 轻微向下
        },
        'data-adv5': {
            'color': '#6A1B9A',  # 鲜艳的紫色
            'marker': 'D',
            'linestyle': ':',
            'linewidth': 3.5,
            'markersize': 12,
            'label': 'Adv Weight = 5',
            'offset': -40  # 向下偏移
        }
    }

    # 获取所有模型名称（假设所有文件夹包含相同的模型）
    all_model_names = set()
    for folder_results in all_results.values():
        all_model_names.update(folder_results.keys())

    model_names = sorted(list(all_model_names))

    if not model_names:
        print("❌ No models found!")
        return

    # 创建显示用的模型名称（只大写首字母，保持其他字母不变）
    display_model_names = [name[0].upper() + name[1:] if name else name for name in model_names]

    # 为每个文件夹绘制折线
    for folder_name in ['original', 'data-adv1', 'data-adv3', 'data-adv5']:
        if folder_name not in all_results:
            print(f"⚠ Warning: {folder_name} not found in results")
            continue

        folder_results = all_results[folder_name]

        # 提取该文件夹下所有模型的指标值
        values = []
        valid_models = []

        for model_name in model_names:
            if model_name in folder_results:
                values.append(folder_results[model_name][metric_key])
                valid_models.append(model_name)
            else:
                # 如果某个模型在当前文件夹中不存在，跳过
                pass

        if not values:
            continue

        # 绘制折线
        style = styles[folder_name]
        x_positions = np.arange(len(valid_models))

        plt.plot(x_positions, values,
                 color=style['color'],
                 marker=style['marker'],
                 linestyle=style['linestyle'],
                 linewidth=style['linewidth'],
                 markersize=style['markersize'],
                 label=style['label'],
                 alpha=0.9,
                 markeredgewidth=2,
                 markeredgecolor='white')

        # 在每个点上添加数值标签，使用错开的偏移量
        for i, (x, y) in enumerate(zip(x_positions, values)):
            plt.annotate(f'{y:.3f}',
                         xy=(x, y),
                         xytext=(0, style['offset']),  # 使用不同的垂直偏移
                         textcoords='offset points',
                         ha='center',
                         fontsize=11,
                         color=style['color'],
                         weight='bold',
                         bbox=dict(boxstyle='round,pad=0.3',
                                   facecolor='white',
                                   edgecolor=style['color'],
                                   alpha=0.8,
                                   linewidth=1.5))

    # 设置x轴标签（模型名称，首字母大写）
    plt.xticks(np.arange(len(model_names)), display_model_names,
               rotation=45, ha='right', fontsize=14, fontweight='bold')

    # 设置y轴刻度
    plt.yticks(fontsize=14, fontweight='bold')

    # 设置标题和标签
    plt.title(f'Model Performance Comparison: {metric_name}\nAcross Different Adversarial Loss Weights',
              fontsize=20, fontweight='bold', pad=25)
    plt.xlabel('Model', fontsize=16, fontweight='bold', labelpad=10)
    plt.ylabel(metric_name, fontsize=16, fontweight='bold', labelpad=10)

    # 设置图例
    plt.legend(loc='best', fontsize=13, framealpha=0.95,
               edgecolor='black', fancybox=True, shadow=True,
               borderpad=1, labelspacing=1)

    # 添加网格
    plt.grid(True, alpha=0.4, linestyle='--', linewidth=1)

    # 设置y轴范围，留出更多空间给标签
    all_values = []
    for folder_results in all_results.values():
        for model_results in folder_results.values():
            all_values.append(model_results[metric_key])

    if all_values:
        y_min = min(all_values) - 0.08
        y_max = max(all_values) + 0.08
        plt.ylim(y_min, y_max)

    # 设置背景颜色
    ax = plt.gca()
    ax.set_facecolor('#F8F9FA')
    plt.gcf().patch.set_facecolor('white')

    # 调整布局
    plt.tight_layout()

    # 保存图片
    plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

    print(f"✓ Saved {metric_name} comparison plot to: {save_path}")





def main():
    """
    主函数
    """
    # 配置路径
    BASE_DIR = "./Benchmark/Tasks/Task/zxt"  # 基础目录，包含所有data-*文件夹
    FOLDER_NAMES = ['original', 'data-adv1', 'data-adv3', 'data-adv5']
    OUTPUT_DIR = "./comparison_plots"  # 输出目录

    print("=" * 70)
    print("Adversarial Loss Weight Comparison Plotter")
    print("=" * 70)

    # 创建输出目录
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

    # 加载所有结果
    print("\nLoading results from folders...")
    all_results = load_results_from_folders(BASE_DIR, FOLDER_NAMES)

    if not all_results:
        print("❌ No results loaded!")
        return

    print("\n" + "=" * 70)
    print("Generating comparison plots...")
    print("=" * 70)

    # 绘制ROC-AUC对比图
    plot_comparison_lines(
        all_results,
        metric_key='roc_auc',
        metric_name='ROC-AUC Score',
        save_path=Path(OUTPUT_DIR) / 'comparison_roc_auc.png'
    )

    # 绘制F1对比图
    plot_comparison_lines(
        all_results,
        metric_key='f1',
        metric_name='F1 Score',
        save_path=Path(OUTPUT_DIR) / 'comparison_f1.png'
    )

    print("\n" + "=" * 70)
    print(f"✓ All plots saved to: {OUTPUT_DIR}")
    print("=" * 70)


if __name__ == "__main__":
    main()