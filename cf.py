import json
import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path


def plot_confusion_matrix(conf_matrix, title, save_path, filename):
    """
    绘制混淆矩阵

    Args:
        conf_matrix: 2x2的混淆矩阵 [[TN, FP], [FN, TP]]
        title: 图表标题
        save_path: 保存路径
        filename: 原始文件名，用于判断颜色
    """
    plt.figure(figsize=(8, 6))

    # 设置中文字体支持（如果需要）
    # plt.rcParams['font.sans-serif'] = ['SimHei']
    # plt.rcParams['axes.unicode_minus'] = False

    # 根据文件名选择颜色
    if 'original' not in filename.lower():
        color = 'Blues'
    else:
        color = 'Reds'

    # 创建热力图
    sns.heatmap(conf_matrix, annot=True, fmt='d', cmap=color,
                cbar=True, square=True,
                xticklabels=['Human (0)', 'AI (1)'],
                yticklabels=['Human (0)', 'AI (1)'],
                annot_kws={'size': 14})

    plt.title(title, fontsize=16, pad=20)
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)

    # 添加额外的统计信息
    tn, fp, fn, tp = conf_matrix[0][0], conf_matrix[0][1], conf_matrix[1][0], conf_matrix[1][1]
    total = tn + fp + fn + tp
    accuracy = (tp + tn) / total

    # 在图下方添加文本信息
    stats_text = f'Accuracy: {accuracy:.4f}\nTotal Samples: {total}'
    plt.text(1, -0.15, stats_text, ha='center', transform=plt.gca().transAxes,
             fontsize=10, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))

    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"✓ Saved: {save_path}")


def batch_plot_confusion_matrices(results_dir, output_dir):
    """
    批量处理文件夹中的所有JSON结果文件并绘制混淆矩阵

    Args:
        results_dir: 包含JSON结果文件的文件夹路径
        output_dir: 保存图片的输出文件夹路径
    """
    results_dir = Path(results_dir)
    output_dir = Path(output_dir)

    # 创建输出目录
    output_dir.mkdir(parents=True, exist_ok=True)

    # 获取所有JSON文件
    json_files = list(results_dir.glob('*.json'))

    if not json_files:
        print(f"❌ No JSON files found in {results_dir}")
        return

    print(f"Found {len(json_files)} JSON files")
    print("=" * 60)

    # 遍历所有JSON文件
    for json_file in sorted(json_files):
        try:
            # 读取JSON文件
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # 提取混淆矩阵
            conf_matrix = np.array(data['conf_matrix'])

            # 生成标题（可以包含一些关键指标）
            #title = f"{json_file.stem}\n"
            title = f"ROC-AUC: {data['roc_auc']:.4f} | "
            title += f"Accuracy: {data['accuracy']:.4f}\n"
            title += f"Precision: {data['precision']:.4f} | "
            title += f"Recall: {data['recall']:.4f} | "
            title += f"F1: {data['f1']:.4f}"

            # 生成输出文件路径（使用原文件名）
            output_path = output_dir / f"{json_file.stem}.png"
            print(json_file.name)
            # 绘制并保存（传递文件名用于颜色判断）
            plot_confusion_matrix(conf_matrix, title, output_path, json_file.name)

        except Exception as e:
            print(f"❌ Error processing {json_file.name}: {str(e)}")

    print("=" * 60)
    print(f"✓ All confusion matrices saved to: {output_dir}")



def main():
    """
    主函数 - 可以修改这里的路径
    """

    RESULTS_DIR = "./Benchmark/Tasks/Task/data-fig"  # JSON文件所在的文件夹
    OUTPUT_DIR = "./confusion_matrices"  # 输出图片的文件夹

    print("Batch Confusion Matrix Plotter")
    print("=" * 60)
    print(f"Results directory: {RESULTS_DIR}")
    print(f"Output directory: {OUTPUT_DIR}")
    print("=" * 60)

    batch_plot_confusion_matrices(RESULTS_DIR, OUTPUT_DIR)


if __name__ == "__main__":
    main()