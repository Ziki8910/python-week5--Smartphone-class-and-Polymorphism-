# main.py

from smartphone import Smartphone, GamingPhone
from polymorphism import Car, Plane, Boat

def demo_smartphone():
    s = Smartphone("TechBrand", "T1000", 128, 50)
    g = GamingPhone("GameCorp", "GamerX", 256, 60, gpu_power=9000)

    print(s.make_call("Alice"))
    print(s.install_app("WhatsApp"))
    print(s.charge(30))
    print(g.play_game("Space Invaders"))
    print(g.charge(20))

def demo_vehicles():
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        print(v.move())

if __name__ == "__main__":
    print("=== Smartphone Demo ===")
    demo_smartphone()
    print("\n=== Polymorphism Demo ===")
    demo_vehicles()
