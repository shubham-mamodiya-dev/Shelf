from conan import ConanFile
from conan.tools.cmake import CMakeDeps, CMakeToolchain


class Shelf(ConanFile):

    name = "shelf"
    version = "0.0.1"

    settings = (
        "os",
        "arch",
        "compiler",
        "build_type",
    )

    requires = ("gtest/1.18.0", "fmt/11.0.2")

    def layout(self):
        # Keep Conan-generated files in a predictable location.
        self.folders.generators = "generators"

    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()

        toolchain = CMakeToolchain(self)
        toolchain.generate()
