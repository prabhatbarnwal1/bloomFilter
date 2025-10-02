
const { BloomFilter } = require("bloom-filters");
m = 67096;
k = 7;
let filter = new BloomFilter(m, k);
N_ITEMS = 7000;
N_TESTS = 3000;

for (let i = 0; i < N_ITEMS; i++) {
  filter.add(`read_post_id_${i}`);
}

const start_time = performance.now();

let falsePositives = 0;
for (let i = 0; i < N_TESTS; i++) {
  search = filter.has(`new_post_id_${7000 + i}`);
  if (search) {
    falsePositives++;
  }
}

const end_time = performance.now();
const duration_ms = end_time - start_time;
const time_per_check_us = (duration_ms / N_TESTS) * 1000; // Convert ms per test to microseconds (µs)


console.log('\n--- TIME TAKEN (Speed) ---');
console.log(`Total time for ${N_TESTS} checks: ${duration_ms.toFixed(3)} ms`);
console.log(`Average time per check (O(k)): ${time_per_check_us.toFixed(2)} µs`);

console.log(`False Positives: ${falsePositives}`);
console.log(
  `False Positive Rate: ${((falsePositives / 3000) * 100).toFixed(2)}%`
);


