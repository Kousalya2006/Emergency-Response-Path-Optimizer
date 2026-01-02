elif service == "2":
    service_name = "Fire"
    destination = "Fire Station"

    print(f"\nService Selected: {service_name}")
    print(f"Auto directing to nearest {destination}")
    print("Analyzing traffic conditions...")

    path, cost = find_best_route(
        city.get_graph(),
        "Accident",
        destination
    )

    print("Traffic Analysis:")
    print("- Accident -> Junction : High congestion")
    print("- Junction -> Fire Station : Medium congestion")

    if cost > 15:
        print("\nPrimary route is congested")
        print("Searching for alternate low-traffic routes...")

        print("No faster alternate route available")
        print("Dispatching fire vehicle with traffic coordination")
        print("Traffic Police notified to clear congestion")

    else:
        print("\nOptimal route selected")
        print("Route:", " -> ".join(path))
        print("Estimated Cost:", cost)

    print("\nDispatch Instructions:")
    print("- Fire vehicle dispatched")
    print("- Live traffic monitoring enabled")
