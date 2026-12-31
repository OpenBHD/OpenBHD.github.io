// Reduce the client's 4K regression captures to 1080p WebP in a single pass.
// Only accept the exact P6 layout emitted by native/capture.cpp.
#include <array>
#include <iostream>
#include <string>
#include <vector>
#include <webp/encode.h>

int main() {
    constexpr int width = 1920, height = 1080;
    constexpr int stride = 3 * width;
    for (auto expected : {"P6", "3840 2160", "255"})
        for (char c : std::string(expected) + "\n")
            if (std::cin.get() != c) return 1;

    std::array<char, 4 * stride> rows;
    std::vector<uint8_t> pixels(stride * height);
    for (int y = 0; y < height; ++y) {
        if (!std::cin.read(rows.data(), rows.size())) return 1;
        auto sample = [&](int i) { return static_cast<unsigned char>(rows[i]); };
        for (int x = 0; x < width; ++x) {
            for (int c = 0; c < 3; ++c) {
                int i = 6 * x + c, j = i + 2 * stride;
                pixels[y * stride + 3 * x + c] =
                    (sample(i) + sample(i + 3) + sample(j) + sample(j + 3) + 2) / 4;
            }
        }
    }
    if (std::cin.peek() != EOF || std::cin.bad()) return 1;
    uint8_t *output = nullptr;
    auto n = WebPEncodeRGB(pixels.data(), width, height, stride, 89, &output);
    if (!n) return 1;
    std::cout.write(reinterpret_cast<const char *>(output), n).flush();
    WebPFree(output);
    return std::cout ? 0 : 1;
}
