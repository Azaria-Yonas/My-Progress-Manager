from pathlib import Path



AGENT_LEVEL_INSTRUCTIONS = Path(__file__).resolve().parent / "AGENT.md"



class Bootstrap():
    """This class manages the bootstrap files for the agent"""

    def __init__(self, files = None):
        self.files = files
        self.data = {}
        self.adata = {}
        self.aload()

    def aload(self):
        with open(AGENT_LEVEL_INSTRUCTIONS, 'r') as f:
            self.adata["Agent Level Instructions"] = f.read()




    def load(self, path):
        if not isinstance(path, Path):
            path = Path(path)
        if self.files is None:
            md_files = sorted(path.glob("*.md"))
        else:
            md_files = [path / name for name in self.files]

        for file in md_files:
            with open(file, "r") as f:
                self.data[file.name] = f.read()

        return self.get_data()

    def get_data(self) -> dict | None:
        return self.adata | self.data 





if __name__ == "__main__":

    boot = Bootstrap()
    boot.load("fetsami/bootstrap/AGENT.md")
    print(boot.data)
    print(boot.get_data())





















