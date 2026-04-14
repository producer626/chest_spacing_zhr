import os
import numpy as np
import nibabel as nib


def load_and_merge_slices(input_folder, output_folder):
    """
    将多个CT切片文件转换为完整的CT图像文件并保存。

    Args:
        input_folder (str): 包含CT切片的输入文件夹。
        output_folder (str): 存放合并CT图像的输出文件夹。
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 1. 获取所有切片文件
    slice_files = [f for f in os.listdir(input_folder) if f.endswith('.npy')]
    if not slice_files:
        print("No .npy files found in the input folder.")
        return

    # 2. 按CT图像名称分组
    grouped_slices = {}
    for slice_file in slice_files:
        # 提取CT图像名称和切片序号
        parts = slice_file.split('_')
        ct_name = parts[0]  # CT图像名称
        slice_index = int(parts[-1].split('.')[0])  # 切片序号

        if ct_name not in grouped_slices:
            grouped_slices[ct_name] = []
        grouped_slices[ct_name].append((slice_index, slice_file))

    # 3. 合并切片为3D图像
    for ct_name, slices in grouped_slices.items():
        # 按切片序号排序
        slices.sort(key=lambda x: x[0], reverse=True)

        # 加载切片并检查形状
        ct_slices = []
        for _, slice_file in slices:
            slice_path = os.path.join(input_folder, slice_file)
            slice_data = np.load(slice_path)  # 加载切片

            # **修复多余维度**：压缩为二维 (256, 256)
            slice_data = np.squeeze(slice_data)  # 去掉多余维度
            slice_data = np.flip(slice_data, axis=0)  # 上下翻转
            # slice_data = np.flip(slice_data, axis=1)  # 左右翻转
            if len(slice_data.shape) != 2:
                raise ValueError(f"Slice {slice_file} shape {slice_data.shape} is not 2D after squeezing.")
            ct_slices.append(slice_data)

        # 堆叠为3D图像 (z, y, x)
        ct_image = np.stack(ct_slices, axis=2)
        ct_image = np.transpose(ct_image, (1,0,2))
        print(f"{ct_name} final shape: {ct_image.shape}")  # 确认最终形状
        ct_image = np.transpose(ct_image, (1, 0, 2))

        # 保存为 .nii.gz 文件
        output_path = os.path.join(output_folder, f"{ct_name}.nii.gz")
        nii_image = nib.Nifti1Image(ct_image, affine=np.eye(4))  # 默认单位矩阵
        header = nii_image.header

        # 设置 pixdim[4] 到 pixdim[7] 为 0
        header['pixdim'][4:8] = 0
        image_data = nii_image.get_fdata()

        # 归一化到 [0, 1]
        # normalized_data = (image_data + 1) / 2.0

        # 创建新的 NIfTI 图像
        normalized_nii_image = nib.Nifti1Image(image_data, affine=nii_image.affine, header=header)

        # 保存归一化后的文件
        nib.save(normalized_nii_image, output_path)
        print(f"Saved: {output_path}")


# 示例用法
input_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/test_reference"  # 替换为切片文件夹路径
output_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/test_reference_20250205"  # 替换为输出文件夹路径
load_and_merge_slices(input_folder, output_folder)

# input_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/12_4_Liver数据集/Label"  # 替换为切片文件夹路径
# output_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/12_4_Liver数据集/Label_CT"  # 替换为输出文件夹路径
# load_and_merge_slices(input_folder, output_folder)


# import os
# import nibabel as nib
# import numpy as np
#
# # 输入和输出文件夹路径
# input_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/12_4_Liver数据集/GroundTruth_CT"  # 替换为切片文件夹路径
# output_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/12_4_Liver数据集/GroundTruth_CT_changeIntensity"  # 替换为输出文件夹路径
#
# # 创建输出文件夹（如果不存在）
# os.makedirs(output_folder, exist_ok=True)
#
# # 设置目标强度范围 [-1000, 1300]
# target_min = -1000
# target_max = 1500
#
# # 遍历输入文件夹中的所有 NIfTI 文件
# for file_name in os.listdir(input_folder):
#     if file_name.endswith(".nii") or file_name.endswith(".nii.gz"):  # 只处理 NIfTI 文件
#         input_path = os.path.join(input_folder, file_name)
#         output_path = os.path.join(output_folder, file_name)
#
#         # 读取 NIfTI 文件
#         nii_image = nib.load(input_path)
#         image_data = nii_image.get_fdata()
#
#         # 获取当前强度范围
#         min_intensity = np.min(image_data)
#         max_intensity = np.max(image_data)
#
#         # 线性映射到目标范围
#         rescaled_data = target_min + (image_data - min_intensity) * (target_max - target_min) / (
#                     max_intensity - min_intensity)
#         # 将映射后的值转换为整数
#         rescaled_data = np.round(rescaled_data).astype(int)  # 四舍五入并转为整数类型
#
#         # 创建新的 NIfTI 图像
#         rescaled_nii_image = nib.Nifti1Image(rescaled_data, affine=nii_image.affine, header=nii_image.header)
#         rescaled_nii_image.header.set_data_dtype(np.int32)
#         # 保存调整后的文件
#         nib.save(rescaled_nii_image, output_path)
#         print(f"文件 {file_name} 已处理并保存到 {output_path}")
#
# print("所有文件已处理完成！")
