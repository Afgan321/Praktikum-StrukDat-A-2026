class Node:
    def __init__(self, id_buku, judul):
        self.id = id_buku
        self.judul = judul
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert_manual(self, id_buku, judul):

        # langkah 1
        new = Node(id_buku, judul)

        # langkah 2
        if self.root is None:
            self.root = new
            print(f"[INSERT] Berhasil memasukkan: ID {id_buku} - {judul}")
            return

        # langkah 3
        p = self.root
        q = self.root

        # langkah 4
        while q is not None and new.id != p.id:

            # langkah 5
            p = q

            # langkah 6
            if new.id < p.id:
                q = p.left
            else:
                q = p.right

        # langkah 7
        if new.id == p.id:
            print("Datanya duplikat")
            return

        # langkah 8
        if new.id < p.id:
            p.left = new
        else:
            p.right = new

        print(f"[INSERT] Berhasil memasukkan: ID {id_buku} - {judul}")


    def search(self, id_buku):
        current = self.root
        while current is not None:
            if id_buku == current.id:
                print(f"[SEARCH] Mencari ID {id_buku}... Ditemukan! Judul: {current.judul}")
                return
            elif id_buku < current.id:
                current = current.left
            else:
                current = current.right

        print(f"[SEARCH] Mencari ID {id_buku}... Data tidak ditemukan.")

    
    def get_min(self):
        current = self.root
        while current.left is not None:
            current = current.left
        return current

    
    def get_max(self):
        current = self.root
        while current.right is not None:
            current = current.right
        return current


    def height(self, node):

        if node is None:
            return -1

        left = self.height(node.left)
        right = self.height(node.right)

        if left > right:
            return left + 1
        else:
            return right + 1


nomor = 1

def traverse_inorder(node):
    global nomor

    if node is not None:
        traverse_inorder(node.left)
        print(f"{nomor}. {node.id} - {node.judul}")
        nomor += 1
        traverse_inorder(node.right)


bst = BinarySearchTree()

print('SISTEM KATALOG PERPUSTAKAAN "ILMU TERANG"')
print("=========================================")

bst.insert_manual(50, "Dasar Pemrograman")
bst.insert_manual(30, "Struktur Data")
bst.insert_manual(70, "Kecerdasan Buatan")
bst.insert_manual(20, "Matematika Diskrit")
bst.insert_manual(40, "Basis Data")
bst.insert_manual(60, "Jaringan Komputer")
bst.insert_manual(80, "Sistem Operasi")

print("\n[INFO] Koleksi Buku (In-Order Traversal):")
traverse_inorder(bst.root)

print()

bst.search(60)
bst.search(100)

minimum = bst.get_min()
maksimum = bst.get_max()

print(f"\n[STATISTIK] ID Terkecil: {minimum.id}")
print(f"[STATISTIK] ID Terbesar: {maksimum.id}")

print(f"[INFO] Tinggi (Height) Tree: {bst.height(bst.root)}")

print("=========================================")
print("Simulasi Selesai!")