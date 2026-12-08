
def create_linked_list():
    return {
        "head": None,
        "tail": None,
        "size": 0
    }


def append(linked_list, data):
    node = {
        "data": data,
        "next": None
    }

    if linked_list["tail"] is None:
        linked_list["head"] = node
        linked_list["tail"] = node
    else:
        linked_list["tail"]["next"] = node
        linked_list["tail"] = node

    linked_list["size"] += 1


def prepend(linked_list, data):
    node = {
        "data": data,
        "next": linked_list["head"]
    }

    linked_list["head"] = node

    if linked_list["tail"] is None:
        linked_list["tail"] = node

    linked_list["size"] += 1


def pop_first(linked_list):
    if linked_list["head"] is None:
        raise IndexError("pop_first from empty LinkedList")

    data = linked_list["head"]["data"]
    linked_list["head"] = linked_list["head"]["next"]

    linked_list["size"] -= 1

    if linked_list["head"] is None:
        linked_list["tail"] = None

    return data


def pop(linked_list):
    if linked_list["head"] is None:
        raise IndexError("pop from empty LinkedList")

    data = linked_list["tail"]["data"]

    if linked_list["head"] is linked_list["tail"]:
        linked_list["head"] = None
        linked_list["tail"] = None
    else:
        current = linked_list["head"]

        while current["next"] is not linked_list["tail"]:
            current = current["next"]

        linked_list["tail"] = current
        linked_list["tail"]["next"] = None

    linked_list["size"] -= 1

    return data


def to_list(linked_list):
    values = []
    current = linked_list["head"]

    while current is not None:
        values.append(current["data"])
        current = current["next"]

    return values


def get_length(linked_list):
    return linked_list["size"]


def display(linked_list):
    values = []
    current = linked_list["head"]

    while current is not None:
        values.append(str(current["data"]))
        current = current["next"]

    return " -> ".join(values)


if __name__ == "__main__":
    linked_list = create_linked_list()

    append(linked_list, 10)
    append(linked_list, 20)

    pop_first(linked_list)

    prepend(linked_list, 5)
    append(linked_list, 40)

    pop(linked_list)

    print(f"Linked list: {display(linked_list)}")
