from sqlalchemy.orm import Session
from main import SessionLocal, ItemModel, engine

def seed_data():
    # Buat session database
    db: Session = SessionLocal()
    
    try:
        # Cek apakah data sudah ada agar tidak duplikat
        if db.query(ItemModel).count() > 0:
            print("Database sudah berisi data. Seeding dibatalkan.")
            return

        # Daftar data yang akan dimasukkan
        items_to_add = [
            ItemModel(name="Laptop Gaming", description="Laptop dengan spek tinggi untuk gaming."),
            ItemModel(name="Mouse Wireless", description="Mouse tanpa kabel dengan sensor optik."),
            ItemModel(name="Keyboard Mechanical", description="Keyboard RGB dengan switch Blue."),
            ItemModel(name="Monitor 4K", description="Monitor resolusi tinggi untuk desain grafis."),
        ]

        # Tambahkan ke session dan commit
        db.add_all(items_to_add)
        db.commit()
        print(f"Berhasil menambahkan {len(items_to_add)} item ke database!")

    except Exception as e:
        print(f"Terjadi kesalahan saat seeding: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()