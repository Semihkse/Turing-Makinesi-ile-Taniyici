class TuringMachine:
    def __init__(self, tape):

        # Bant yapısı
        self.tape = list(tape) + [' ']
        self.head = 0

        # Başlangıç durumu
        self.state = "q0"

        # Kabul / Red durumları
        self.accept_state = "q_accept"
        self.reject_state = "q_reject"

        # Adım sayacı
        self.step_count = 1

        # Transition (Geçiş) Tablosu
        self.transitions = {

            ("q0", "digit"): ("q1", "R"),
            ("q1", "digit"): ("q2", "R"),

            ("q2", "uppercase"): ("q3", "R"),
            ("q3", "uppercase"): ("q4", "R"),

            ("q4", "digit"): ("q5", "R"),
            ("q5", "digit"): ("q6", "R"),
            ("q6", "digit"): ("q7", "R"),

            ("q7", "blank"): ("q_accept", "S")
        }

    # Mevcut karakteri oku
    def read_symbol(self):
        return self.tape[self.head]

    # Karakter tipini belirle
    def get_symbol_type(self, symbol):

        if symbol.isdigit():
            return "digit"

        elif symbol.isupper() and symbol.isalpha():
            return "uppercase"

        elif symbol == " ":
            return "blank"

        else:
            return "invalid"

    # Kafayı hareket ettir
    def move_head(self, direction):

        if direction == "R":
            self.head += 1

        elif direction == "L":
            self.head -= 1

    # Bant görünümü
    def get_tape_view(self):

        tape_view = ""

        for i, ch in enumerate(self.tape):

            if ch == " ":
                ch = "_"

            if i == self.head:
                tape_view += f"[{ch}]"

            else:
                tape_view += ch

        return tape_view

    # Tablo başlığı
    def print_table_header(self):

        print("\n" + "=" * 110)

        print(
            f"{'Adım':<8}"
            f"{'Mevcut Durum':<20}"
            f"{'Okunan':<15}"
            f"{'Sonraki Durum':<20}"
            f"{'Hareket':<12}"
            f"{'Kafa':<10}"
            f"{'Bant Durumu'}"
        )

        print("=" * 110)

    # Tablo satırı yazdır
    def print_step(
        self,
        current_state,
        current_symbol,
        next_state,
        movement
    ):

        print(
            f"{self.step_count:<8}"
            f"{current_state:<20}"
            f"{current_symbol:<15}"
            f"{next_state:<20}"
            f"{movement:<12}"
            f"{self.head:<10}"
            f"{self.get_tape_view()}"
        )

        self.step_count += 1

    # Bir adım çalıştır
    def step(self):

        current_state = self.state
        current_symbol = self.read_symbol()

        # Karakter tipini belirle
        symbol_type = self.get_symbol_type(current_symbol)

        # Varsayılan değerler
        next_state = self.reject_state
        movement = "S"

        # Transition tablosunda geçiş ara
        transition_key = (current_state, symbol_type)

        if transition_key in self.transitions:

            next_state, movement = self.transitions[transition_key]

        else:
            next_state = self.reject_state
            movement = "S"

        # Tablo satırını yazdır
        self.print_step(
            current_state,
            current_symbol,
            next_state,
            movement
        )

        # State güncelle
        self.state = next_state

        # Kafa hareketi
        if movement != "S":
            self.move_head(movement)

    # Makineyi çalıştır
    def run(self):

        self.print_table_header()

        while (
            self.state != self.accept_state
            and self.state != self.reject_state
        ):

            self.step()

        print("=" * 110)

        if self.state == self.accept_state:
            print("\nSONUÇ: KABUL")

        else:
            print("\nSONUÇ: RED")


# ---------------- MAIN ----------------

plate = input("Plaka giriniz: ")

tm = TuringMachine(plate)
tm.run()
