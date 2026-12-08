if __name__ == "__main__":
    for bulls in range(101):
        for cows in range(101 - bulls):
            calves = 100 - bulls - cows
            if 20 * bulls + 10 * cows + calves == 200:
                print(f"Быки: {bulls}, коровы: {cows}, телята: {calves}")
