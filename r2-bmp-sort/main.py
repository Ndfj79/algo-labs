import os
import sys


def quick_sort(nums, frames, counter, left=0, right=None):
    if right is None:
        right = len(nums) - 1
    if left >= right:
        return
    pivot_index = partition(nums, frames, counter, left, right)
    quick_sort(nums, frames, counter, left, pivot_index - 1)
    quick_sort(nums, frames, counter, pivot_index + 1, right)


def partition(nums, frames, counter, left, right):
    pivot = nums[left]
    i = left + 1
    j = right

    while True:
        while i <= j and nums[i] < pivot:
            i += 1
        while i <= j and nums[j] >= pivot:
            j -= 1
        if i >= j:
            break

        nums[i], nums[j] = nums[j], nums[i]

        counter[0] += 1
        if counter[0] % 100 == 0:
            frames.append(nums[:])

        i += 1
        j -= 1

    nums[left], nums[j] = nums[j], nums[left]
    return j


def make_header(src_header, width, height):
    row = (width * 3 + 3) // 4 * 4
    h = bytearray(src_header[:54])
    h[2:6] = (54 + row * height).to_bytes(4, 'little')
    h[10:14] = (54).to_bytes(4, 'little')
    return bytes(h)


def build_pixel_data(pixels, width, height):
    pad = b'\x00' * ((4 - (width * 3) % 4) % 4)
    out = bytearray()
    for y in range(height):
        for x in range(width):
            out += bytes(pixels[y * width + x])
        out += pad
    return bytes(out)


def save_frames(frames, header, width, height):
    os.makedirs('./frames', exist_ok=True)
    for i, frame in enumerate(frames):
        with open(f'./frames/frame_{i:05d}.bmp', 'wb') as f:
            f.write(header)
            f.write(build_pixel_data([item[2] for item in frame], width, height))


if __name__ == '__main__':
    args = sys.argv[1:]
    params = {}
    frames = []
    counter = [0]

    if len(args) == 0:
        sys.exit("нужно ввести аргументы")
    for i in range(len(args) - 1):
        if args[i].startswith("--"):
            params[args[i][2:]] = args[i + 1]

    with open(params['keys'], 'r', encoding='utf-8') as numbers_file:
        n = int(numbers_file.readline().strip())
        nums = [int(line) for line in numbers_file.read().split()]

    with open(params['bmp'], 'rb') as f:
        data = f.read()

    # разбор заголовка
    data_offset = int.from_bytes(data[10:14], 'little')
    width = int.from_bytes(data[18:22], 'little', signed=True)
    height = int.from_bytes(data[22:26], 'little', signed=True)
    height = abs(height)
    row_size = (width * 3 + 3) // 4 * 4

    header = make_header(data, width, height)

    px_list = []
    for y in range(height):
        base = data_offset + y * row_size
        for x in range(width):
            p = base + x * 3
            px_list.append(list(data[p:p + 3]))

    px_nums_lst = [(nums[i], i, px_list[i]) for i in range(min(len(nums), len(px_list)))]

    quick_sort(px_nums_lst, frames, counter, 0, len(px_nums_lst) - 1)

    with open(params['out'], 'wb') as f:
        f.write(header)
        f.write(build_pixel_data([item[2] for item in px_nums_lst], width, height))

    save_frames(frames, header, width, height)