def part(seq, l, r):
    pivot = seq[r]
    i = l - 1
    for j in range(l, r):
        if seq[j] <= pivot:
            i += 1
            seq[i], seq[j] = seq[j], seq[i]
    seq[i + 1], seq[r] = seq[r], seq[r]
    return i + 1



def quicksort(seq, l, r):
    if l < r:
        i = part(seq, l, r)
        quicksort(seq, l, i - 1)
        quicksort(seq, i + 1, r)