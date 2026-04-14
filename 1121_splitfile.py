import os
import random
import shutil
from collections import defaultdict


def split_and_move_files(folder_path, test_folder_path, test_count=2):
    """
    将文件夹中的文件按前缀分组，随机挑选部分作为测试集并移动到新文件夹。

    :param folder_path: 原始文件夹路径
    :param test_folder_path: 测试集文件夹路径
    :param test_count: 每个前缀随机挑选的文件数量
    """
    # 获取文件夹中所有的 .nii.gz 文件
    all_files = [f for f in os.listdir(folder_path) if f.endswith(".nii.gz")]

    # 按前缀分组文件名
    prefix_groups = defaultdict(list)
    for file_name in all_files:
        prefix = file_name.split("_")[0]  # 获取文件名最前面的序号作为前缀
        prefix_groups[prefix].append(file_name)

    # 创建测试集文件夹（如果不存在）
    os.makedirs(test_folder_path, exist_ok=True)

    # 按前缀随机挑选测试集并移动文件
    test_files = []
    for prefix, files in prefix_groups.items():
        if len(files) <= test_count:
            selected_files = files  # 如果文件数量少于等于 test_count，全选
        else:
            selected_files = random.sample(files, test_count)  # 随机挑选 test_count 个文件

        test_files.extend(selected_files)

        # 移动选中的文件到测试集文件夹
        for file_name in selected_files:
            src_path = os.path.join(folder_path, file_name)
            dest_path = os.path.join(test_folder_path, file_name)
            shutil.move(src_path, dest_path)  # 移动文件
            print(f"已移动: {file_name} -> {test_folder_path}")

    print("\n测试集文件列表:")
    print(test_files)
    print("\n文件已成功划分并移动！")


# 示例用法
# source_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset106_TotalSegmentator_wholebodybetter/labelsTr"  # 替换为原始文件夹路径
# test_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset106_TotalSegmentator_wholebodybetter/labelsTs"  # 替换为测试集文件夹路径
# split_and_move_files(source_folder, test_folder)


def move_labels_to_test(imagesTs_path, labelsTr_path, labels_test_path):
    """
    根据 `imagesTs` 文件夹中的文件名，将 `labelsTr` 中对应的标签文件划分到新测试集标签文件夹。

    :param imagesTs_path: 测试集图像文件夹路径
    :param labelsTr_path: 训练集标签文件夹路径
    :param labels_test_path: 测试集标签文件夹路径
    """
    # 获取 imagesTs 文件夹中的文件名（去掉扩展名）
    test_files = [os.path.splitext(f)[0] for f in os.listdir(imagesTs_path) if f.endswith(".nii.gz")]

    # 创建测试集标签文件夹（如果不存在）
    os.makedirs(labels_test_path, exist_ok=True)

    # 遍历 test_files，找到对应的标签文件并移动
    for test_file in test_files:
        label_file = test_file.replace('_0000.nii', '.nii.gz')  # 标签文件的完整文件名
        src_path = os.path.join(labelsTr_path, label_file)
        dest_path = os.path.join(labels_test_path, label_file)

        if os.path.exists(src_path):
            shutil.move(src_path, dest_path)  # 将标签文件移动到测试集标签文件夹
            print(f"已移动: {label_file} -> {labels_test_path}")
        else:
            print(f"未找到标签文件: {label_file}，请检查文件是否存在于 {labelsTr_path}")

    print("\n文件划分完成！")


# 示例用法
imagesTs_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset108_4Dliver/imagesTs"  # 替换为 imagesTs 文件夹路径
labelsTr_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset108_4Dliver/labelsTr"  # 替换为 labelsTr 文件夹路径
labels_test_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset108_4Dliver/labelsTs"  # 替换为目标测试集标签文件夹路径

move_labels_to_test(imagesTs_folder, labelsTr_folder, labels_test_folder)
