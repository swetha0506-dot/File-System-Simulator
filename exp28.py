class Node:
    def __init__(self, name, node_type="dir", size=0, permission="rw"):
        self.name = name
        self.type = node_type
        self.children = {}
        self.size = size
        self.permission = permission


class FileSystem:
    def __init__(self, quota=100):
        self.root = Node("/")
        self.current = self.root
        self.path = [self.root]
        self.quota = quota
        self.used = 0

    def mkdir(self, name):
        if name in self.current.children:
            print("Directory already exists")
            return

        self.current.children[name] = Node(name, "dir")
        print("Directory created")

    def touch(self, name, size=1):
        if self.used + size > self.quota:
            print("Disk quota exceeded")
            return

        if name in self.current.children:
            print("File already exists")
            return

        self.current.children[name] = Node(name, "file", size)
        self.used += size
        print("File created")

    def ls(self):
        for item in self.current.children.values():
            print(item.name, "(" + item.type + ")")

    def cd(self, name):

        if name == "..":
            if len(self.path) > 1:
                self.path.pop()
                self.current = self.path[-1]
            return

        if name in self.current.children and self.current.children[name].type == "dir":
            self.current = self.current.children[name]
            self.path.append(self.current)
        else:
            print("Directory not found")

    def rm(self, name):
        if name not in self.current.children:
            print("File/Directory not found")
            return

        node = self.current.children[name]

        if node.permission != "rw":
            print("Permission denied")
            return

        if node.type == "file":
            self.used -= node.size

        del self.current.children[name]

        print("Removed")


fs = FileSystem()

while True:
    cmd = input(">> ").split()

    if not cmd:
        continue

    if cmd[0] == "mkdir":
        fs.mkdir(cmd[1])

    elif cmd[0] == "touch":
        fs.touch(cmd[1])

    elif cmd[0] == "ls":
        fs.ls()

    elif cmd[0] == "cd":
        fs.cd(cmd[1])

    elif cmd[0] == "rm":
        fs.rm(cmd[1])

    elif cmd[0] == "exit":
        break

    else:
        print("Unknown command")