# refactor_solid.py

from dataclasses import dataclass
from abc import ABC, abstractmethod
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
LOGGER = logging.getLogger('REFACTOR')

# --- MODEL SEDERHANA (Order) ---
@dataclass
class Order:
    customer_name: str
    total_price: float
    status: str = "open"

# =========================================================================
# === BAGIAN 1: KODE BERMASALAH (The God Class - PELANGGARAN SRP, OCP, DIP) ===
# =========================================================================

class OrderManager_BAD:
    """
    Kelas ini melanggar SRP (tangani Checkout, Pembayaran, Notifikasi) 
    dan OCP/DIP (Logika if/else pembayaran hardcoded).
    """
    def process_checkout(self, order: Order, payment_method: str):
        LOGGER.warning(f"Memulai checkout untuk {order.customer_name} (KODE BURUK)")

        # LOGIKA PEMBAYARAN (PELANGGARAN OCP/DIP)
        if payment_method == "credit_card":
            # Logika detail implementasi hardcoded di sini
            LOGGER.warning("Processing Credit Card...")
            payment_success = True
        elif payment_method == "bank_transfer":
            # Logika detail implementasi hardcoded di sini
            LOGGER.warning("Processing Bank Transfer...")
            payment_success = True
        else:
            LOGGER.error("Metode pembayaran tidak valid.")
            return False

        if payment_success:
            # LOGIKA NOTIFIKASI (PELANGGARAN SRP)
            LOGGER.warning(f"Mengirim notifikasi ke {order.customer_name}...")
            order.status = "paid"
            return True
        return False


# =========================================================================
# === BAGIAN 2: REFACTORING SOLID (IMPLEMENTASI SRP, OCP, DIP) ===
# =========================================================================

# --- 2.1 KONTRAK ABSTRAKSI (Interfaces) ---

class IPaymentProcessor(ABC):
    """Kontrak: Semua prosesor pembayaran harus punya method 'process'."""
    @abstractmethod
    def process(self, order: Order) -> bool:
        pass

class INotificationService(ABC):
    """Kontrak: Semua layanan notifikasi harus punya method 'send'."""
    @abstractmethod
    def send(self, order: Order):
        pass

# --- 2.2 IMPLEMENTASI KONKRIT (Plug-in) ---

class CreditCardProcessor(IPaymentProcessor):
    def process(self, order: Order) -> bool:
        LOGGER.info(f"Payment: Memproses Kartu Kredit untuk Rp{order.total_price:,.0f}")
        return True

class BankTransferProcessor(IPaymentProcessor):
    def process(self, order: Order) -> bool:
        LOGGER.info(f"Payment: Memproses Transfer Bank untuk Rp{order.total_price:,.0f}")
        return True

class EmailNotifier(INotificationService):
    def send(self, order: Order):
        LOGGER.info(f"Notification: Mengirim email konfirmasi ke {order.customer_name} terkait pesanan Rp{order.total_price:,.0f}")

# --- 2.3 KELAS KOORDINATOR (SRP & DIP) ---

class CheckoutService_SOLID:
    """
    Tanggung jawab tunggal: Hanya mengkoordinasikan checkout. 
    Menerapkan DI (Dependency Injection).
    """
    def __init__(self, payment_processor: IPaymentProcessor, notifier: INotificationService):
        # Dependency Injection: Bergantung pada Abstraksi, bukan Konkrit.
        self.payment_processor = payment_processor
        self.notifier = notifier

    def run_checkout(self, order: Order) -> bool:
        LOGGER.info(f"Checkout: Memulai proses untuk {order.customer_name} (KODE SOLID)")

        # 1. DELEGASI PEMBAYARAN
        payment_success = self.payment_processor.process(order) # Delegasi 1

        if payment_success:
            order.status = "paid"
            
            # 2. DELEGASI NOTIFIKASI
            self.notifier.send(order) # Delegasi 2
            
            LOGGER.info("Checkout Sukses.")
            return True
        
        LOGGER.error("Checkout Gagal.")
        return False

# =========================================================================
# === BAGIAN 3: EKSEKUSI, PEMBUKTIAN OCP, DAN PROGRAM UTAMA ===
# =========================================================================

# --- 3.1 SKENARIO 1: Penggunaan Kode Buruk (Old Way) ---
def run_scenario_bad():
    LOGGER.critical("\n--- SKENARIO 1: KODE BURUK (SEBELUM REFACTOR) ---")
    bad_order = Order(customer_name="Budi", total_price=500000)
    manager_bad = OrderManager_BAD()
    manager_bad.process_checkout(bad_order, payment_method="credit_card")
    LOGGER.critical("-" * 50)

# --- 3.2 SKENARIO 2: Penggunaan Kode SOLID (Refactored) ---
def run_scenario_solid():
    LOGGER.critical("\n--- SKENARIO 2: KODE SOLID (SESUDAH REFACTOR) ---")
    
    # 1. Setup Dependencies
    andi_order = Order(customer_name="Andi", total_price=1000000)
    email_service = EmailNotifier()
    cc_processor = CreditCardProcessor()

    # 2. Inject Dependencies
    checkout_cc = CheckoutService_SOLID(
        payment_processor=cc_processor, 
        notifier=email_service
    )
    
    # 3. Jalankan Checkout
    checkout_cc.run_checkout(andi_order)
    LOGGER.critical("-" * 50)

# --- 3.3 SKENARIO 3: PEMBUKTIAN OCP (MENAMBAH QRIS TANPA MENGUBAH CheckoutService_SOLID) ---

class QrisProcessor(IPaymentProcessor):
    """Implementasi Pembayaran QRIS yang baru ditambahkan."""
    def process(self, order: Order) -> bool:
        LOGGER.info(f"Payment: Memproses QRIS untuk Rp{order.total_price:,.0f}")
        return True

def run_scenario_ocp():
    LOGGER.critical("\n--- SKENARIO 3: PEMBUKTIAN OCP (TAMBAH QRIS) ---")
    
    budi_order = Order(customer_name="Budi", total_price=750000)
    qris_processor = QrisProcessor() 
    email_service = EmailNotifier()
    
    # KODE TIDAK BERUBAH: Kelas CheckoutService_SOLID tetap sama.
    # Cukup ganti (inject) dependency processor-nya.
    checkout_qris = CheckoutService_SOLID(
        payment_processor=qris_processor, # <-- Implementasi baru di-inject di sini!
        notifier=email_service
    )
    
    checkout_qris.run_checkout(budi_order)
    LOGGER.critical("-" * 50)


# --- PROGRAM UTAMA ---
if __name__ == "__main__":
    run_scenario_bad()
    run_scenario_solid()
    run_scenario_ocp()