// Exercise the real F10 catalog reader with a game-independent station.
#include "../src/kit_catalog.h"
#include <cstdio>
#include <cassert>

struct Entry {
    const char *name, *display, *lower;
    uint64_t type;
};
static_assert(sizeof(Entry) == 0x20);
static Entry first[] = {{"dozer","Dozer",nullptr,0x100},{"truck","Truck",nullptr,0x100}};
static Entry second[] = {{"dozer","Dozer",nullptr,0x100},{"loader","Loader",nullptr,0x100}};
static Entry* rows = first;

uint32_t kit::bring::Catalog(const uint8_t** data, uint32_t* stock) {
    *stock = 1;
    *data = reinterpret_cast<const uint8_t*>(rows);
    return rows ? 2 : 0;
}
const kit::SpawnerReplacement* kit::FindSpawnerReplacement(const char*) { return nullptr; }

int main() {
    kit::spawner::StationCatalog catalog;
    const auto& items = catalog.items;
    auto log = [](const char*, ...) {};
    catalog.Refresh(1, log);
    assert(items.size() == 2 && items[1].cls == "truck" && items[0].mod.empty());
    rows = second;
    catalog.Refresh(1, log);
    assert(items[1].cls == "loader" && !items[1].mod.empty());
    char name[] = "bucket";
    rows[1] = {name, "Bucket", nullptr, 0x101};
    catalog.Refresh(1, log);
    assert(items[1].cls == "bucket");
    strcpy_s(name, "forks");
    catalog.Refresh(1, log, true);
    assert(items[1].cls == "forks");
    strcpy_s(name, "plow");
    catalog.Refresh(2, log);
    assert(items[1].cls == "plow");
    rows = nullptr;
    catalog.Refresh(2, log);
    assert(items.empty());
    puts("PASS F10 same-size catalog reload, in-place update, site switch and empty catalog");
}
