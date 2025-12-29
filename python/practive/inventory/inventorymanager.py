# main 로직 작성
# TODO
from inventory import Inventory

def main():
    try:
        inv = Inventory()
        inv.inventory_start()
    except Exception as e:
        print(e)
    finally:
        inv.db.close()

if __name__ == "__main__":
    main()