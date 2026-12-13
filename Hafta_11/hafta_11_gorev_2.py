
# Açıklama: Görev 2 - Genel Matris Çarpımı ve Birim Matris


def birim(n):
    matris = [[0] * n for _ in range(n)]
    for i in range(n):
        matris[i][i] = 1
    return matris


def carp(A, B):
    if not A or not B or not A[0] or not B[0]:
        return None

    r = len(A)
    n_a = len(A[0])
    n_b = len(B)
    c = len(B[0])

    if n_a != n_b:
        return None

    sonuc = [[0] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            toplam = 0
            for k in range(n_a):
                toplam += A[i][k] * B[k][j]
            sonuc[i][j] = toplam

    return sonuc


def main():
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]

    print("carp(A, B) ->", carp(A, B))
    print("carp(A, A) ->", carp(A, A))
    print("carp(A, birim(3)) == A ->", carp(A, birim(3)) == A)


if __name__ == "__main__":
    main()