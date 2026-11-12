import sys


def quick_sort(nums, frames, сounter, left=0, right=None):
    if right is None:
        right = len(nums)-1
    if left >= right:
        return
    else:
        pivot_index = partition(nums, frames, сounter, left, right)

        quick_sort(nums, frames, сounter, left, pivot_index-1)
        quick_sort(nums, frames, сounter, pivot_index+1, right)

def partition(nums, frames, сounter, left, right):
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

        сounter += 1
        if сounter % 100 == 0:
            frames.append(nums[:])

        i += 1
        j -= 1

    nums[left], nums[j] = nums[j], nums[left]
    return j

def save_frames(frames, headers):
    for i in range(len(frames)):
        with open(f'./frames/frame_{i:05d}.bmp', 'wb') as f:
            f.write(headers)
            for j in range(len(frames[i])):
                f.write(bytes(frames[i][j][2]))


if __name__ == '__main__':
    args = sys.argv[1:]
    params = {}
    frames = []
    counter = 0

    if len(args) == 0:
        sys.exit("нужно ввести аргументы")
    else:
        for i in range(len(args) - 1):
            if args[i].startswith("--"):
                params[args[i][2:]] = args[i + 1]

    with open(params['keys'], 'r', encoding='utf-8') as numbers_file:
        n = int(numbers_file.readline().strip())

        with open(params['bmp'], 'rb') as f:
                headers = f.read(54)

                pixels = [i for i in f.read()]

                px_list = [[pixels[i], pixels[i+1], pixels[i+2]] for i in range(0, len(pixels)-2, 3)]
                nums = [int(i.strip()) for i in numbers_file.readlines() ]

                px_nums_lst = []
                for i in range(len(nums)):
                    px_nums_lst.append((nums[i], i, px_list[i]))

        quick_sort(px_nums_lst, frames, counter, 0, len(px_nums_lst)-1)
        #px_nums_lst.sort()

        with open(params['out'], 'wb') as f:
            f.write(headers)
            for i in range(len(px_nums_lst)):
                f.write(bytes(px_nums_lst[i][2]))

        save_frames(frames, headers)