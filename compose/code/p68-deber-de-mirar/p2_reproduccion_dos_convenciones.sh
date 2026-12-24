#!/bin/bash
# 68-L1 — THE REPRODUCTION ROW THAT CAUGHT THE INSTRUMENT, NOT THE WORLD.
# pase 67 published frappe/erpnext license.txt as 35.148 B / 8b1ba204bb69.
# Re-measured as served: 35.149 B / 3972dc9744f6.  One byte.  Cause:
#   body=$(curl -s ...)   <-- command substitution STRIPS trailing newlines
#   n=$(printf "%s" "$body" | wc -c)
# So the published figure is sha256(file minus trailing \n), NOT sha256(file).
# PROOF, and the control that shows it is not uniform across this KB:
#   erpnext  @develop  license.txt : file 35149/3972dc9744f6  stripped 35148/8b1ba204bb69 <- pase 67 = STRIPPED
#   huly     @develop  LICENSE     : file 14197/8c349f80764d  stripped 14196/209fe24bf556 <- pase 67 = STRIPPED
#   cyclonedx 1.6 schema           : file 262666/18f57f748259 stripped 262665/971d4eeed501 <- pase 66+67 = FILE
#   bifrost  @dev      LICENSE     : file 11308/9108c6efb701  stripped 11308/9108c6efb701 <- NO trailing \n, identical
# => The KB publishes TWO incompatible conventions under ONE label (`sha256_12`),
#    and a mismatch therefore cannot be read as drift. Label it or drop it.
set -e
probe () { # url label
  curl -s -o /tmp/_r.bin "$1"
  printf "%s" "$(cat /tmp/_r.bin)" > /tmp/_r.strip
  printf "%-34s file=%-8s %-13s  stripped=%-8s %s\n" "$2" \
    "$(wc -c < /tmp/_r.bin)"   "$(sha256sum /tmp/_r.bin   | cut -c1-12)" \
    "$(wc -c < /tmp/_r.strip)" "$(sha256sum /tmp/_r.strip | cut -c1-12)"
}
probe https://raw.githubusercontent.com/frappe/erpnext/develop/license.txt            "erpnext/license.txt"
probe https://raw.githubusercontent.com/hcengineering/platform/develop/LICENSE        "huly/LICENSE"
probe https://raw.githubusercontent.com/CycloneDX/specification/master/schema/bom-1.6.schema.json "cyclonedx-1.6"
probe https://raw.githubusercontent.com/maximhq/bifrost/dev/LICENSE                   "bifrost/LICENSE"
