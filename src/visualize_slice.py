import argparse
import nibabel as nib
import matplotlib.pyplot as plt


def visualize(image_path, mask_path, slice_index, output_path):
    image = nib.load(image_path).get_fdata()
    mask = nib.load(mask_path).get_fdata()

    img_slice = image[slice_index, :, :]
    mask_slice = mask[slice_index, :, :]

    plt.figure(figsize=(6, 6))
    plt.imshow(img_slice, cmap="gray")
    plt.imshow(mask_slice, cmap="Reds", alpha=0.4)
    plt.axis("off")
    plt.title(f"CT Slice {slice_index} - Nodule Mask Overlay")
    plt.savefig(output_path, bbox_inches="tight", dpi=200)
    plt.close()

    print(f"Görsel oluşturuldu: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True)
    parser.add_argument("--mask", required=True)
    parser.add_argument("--slice", type=int, default=32)
    parser.add_argument("--output", default="nodule_overlay.png")
    args = parser.parse_args()

    visualize(args.image, args.mask, args.slice, args.output)
