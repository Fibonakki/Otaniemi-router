from RoadNetwork import RoadNetwork
from Router import Router


def test_nearest_node_returns_closest_node():
    network = RoadNetwork()
    network.nodes = [(0.0, 0.0), (5.0, 5.0)]

    assert network.nearest_node(5.1, 5.1) == (5.0, 5.0)

def test_distance_calculator():
    network = RoadNetwork()

    assert network.calculate_distance((0, 0), (0, 0)) == 0

def test_distance_calculator_triangle():
    network = RoadNetwork()

    assert network.calculate_distance((0, 0), (3, 4)) == 5

def mock_test_network():

    network = RoadNetwork()

    first = (0, 0)
    second = (1, 0)
    third = (2, 0)
    fourth = (0,10)

    network.nodes = [first, second, third, fourth]

    network.add_road(first, second, 1, 10, 8)
    network.add_road(second, third, 1, 10, 8)
    network.add_road(first, fourth, 10, 180, 1)
    network.add_road(fourth, third, 10, 180, 1)

    return network


def test_shorthest_path():

    network = mock_test_network()
    router = Router(network)

    path = router.find_shortest_or_fastest_path(0, 0, 2, 0, 'shortest', {1, 8})

    assert path == [(0, 0), (1, 0), (2, 0)]

def test_fastest_path():
    network = mock_test_network()
    router = Router(network)

    path = router.find_shortest_or_fastest_path(0, 0, 2, 0, 'fastest', {1, 8})

    assert path == [(0, 0), (0, 10), (2, 0)]