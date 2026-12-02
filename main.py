import os

# The GPS itself speaks: flat, passive-aggressive, done arguing.
TEXT = "Turn left in 200 metres, into the river. You wanted the scenic route, and I am done arguing about it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
