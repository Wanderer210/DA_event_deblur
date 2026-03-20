# -*- coding: utf-8 -*-
import os
import h5py

src_dir = "/home/zy/data/zy/zhaoyue/Datasets/REBlur_EFNet/test"
dst_dir = "/home/zy/data/zy/zhaoyue/Datasets/MAENet_REBlur/test"

overwrite = True   # 目标文件里若已存在 sharp_images，是否覆盖


def copy_sharp_images(src_h5_path, dst_h5_path, overwrite=True):
    print(f"\nProcessing: {os.path.basename(src_h5_path)}")

    if not os.path.exists(src_h5_path):
        print(f"  [Skip] source not found: {src_h5_path}")
        return

    if not os.path.exists(dst_h5_path):
        print(f"  [Skip] target not found: {dst_h5_path}")
        return

    with h5py.File(src_h5_path, "r") as f_src, h5py.File(dst_h5_path, "a") as f_dst:
        if "sharp_images" not in f_src:
            print("  [Skip] source has no 'sharp_images'")
            return

        # 如果目标中已有 sharp_images
        if "sharp_images" in f_dst:
            if overwrite:
                del f_dst["sharp_images"]
                print("  [Info] existing 'sharp_images' removed from target")
            else:
                print("  [Skip] target already has 'sharp_images'")
                return

        # 创建目标组
        dst_group = f_dst.create_group("sharp_images")
        src_group = f_src["sharp_images"]

        # 复制 group 属性
        for k, v in src_group.attrs.items():
            dst_group.attrs[k] = v

        # 复制每个 dataset
        copied = 0
        for dname in sorted(src_group.keys()):
            src_dset = src_group[dname]

            dst_dset = dst_group.create_dataset(
                dname,
                data=src_dset[()],
                dtype=src_dset.dtype
            )

            # 复制 dataset 属性
            for k, v in src_dset.attrs.items():
                dst_dset.attrs[k] = v

            copied += 1

        print(f"  [OK] copied {copied} sharp images")

        # 简单检查
        if "images" in f_dst:
            n_img = len(f_dst["images"].keys())
            n_sharp = len(f_dst["sharp_images"].keys())
            if n_img == n_sharp:
                print(f"  [Check] images count == sharp_images count == {n_img}")
            else:
                print(f"  [Warn] images count = {n_img}, sharp_images count = {n_sharp}")


def main():
    src_files = sorted([f for f in os.listdir(src_dir) if f.endswith(".h5")])

    if len(src_files) == 0:
        print("No .h5 files found in source directory.")
        return

    print(f"Found {len(src_files)} h5 files in source directory.")

    for fname in src_files:
        src_h5_path = os.path.join(src_dir, fname)
        dst_h5_path = os.path.join(dst_dir, fname)
        copy_sharp_images(src_h5_path, dst_h5_path, overwrite=overwrite)

    print("\nAll done.")


if __name__ == "__main__":
    main()