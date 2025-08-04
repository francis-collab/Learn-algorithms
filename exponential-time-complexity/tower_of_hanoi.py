def tower_of_hanoi(n, source, target, aux):
    if n > 0:
        # Move n-1 disks from source to auxiliary
        tower_of_hanoi(n-1, source, aux, target)
        # Move the nth disk from source to target
        print(f"Move disk {n} from {source} to {target}")
        # Move n-1 disks from auxiliary to target
        tower_of_hanoi(n-1, aux, target, source)
# Example usage
n = 3  # Number of disks
tower_of_hanoi(n, 'A', 'C', 'B')
print(f"Completed Tower of Hanoi with {n} disks.")
