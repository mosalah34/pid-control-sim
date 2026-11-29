from . import PID, simulate, metrics


def main():
    print("Simulated plant with made-up parameters, not a real heater.")
    for name, pid in {"P only": PID(0.5), "PI": PID(0.5, 0.01), "PID": PID(0.5, 0.01, 5.0)}.items():
        m = metrics(simulate(pid), 50.0)
        st = "never" if m["settling_time"] is None else f"{m['settling_time']:.0f}s"
        print(f"{name:7} overshoot {m['overshoot']:.2f}  settling {st}  final error {m['final_error']:.2f}")


if __name__ == "__main__":
    main()
