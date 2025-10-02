# Bloom Filter Analysis Project

## Overview

This project demonstrates the implementation and analysis of a Bloom Filter data structure, focusing on performance metrics and parameter optimization.

## Project Structure

- `index.js` - JavaScript implementation of Bloom Filter testing
- `graph.py` - Python visualization of experimental results
- `package.json` - Project dependencies

## Requirements

### Node.js Environment

- Node.js (v14 or higher)
- NPM packages:
  - bloom-filters

### Python Environment

- Python 3.x
- Required packages:
  - matplotlib
  - numpy

## Installation

1. Install Node.js dependencies:

```bash
npm install bloom-filters
```

2. Install Python dependencies:

```bash
pip install matplotlib numpy
```

## Usage

### Running Performance Tests

Execute the performance test script:

```bash
node index.js
```

This will output:

- Average lookup time per operation
- Total test duration
- Actual false positive rate
- Number of false positives detected

### Generating Visualization Graphs

Run the Python visualization script:

```bash
python graph.py
```

This generates two graphs:

1. Filter Size vs False Positive Rate
2. Hash Functions vs False Positive Rate

## Parameters Used

- Filter Size (m): 67,096 bits
- Hash Functions (k): 7
- Test Items: 7,000
- Verification Tests: 3,000
- Target False Positive Rate: 1%

## Experimental Results

### Performance Metrics

- Memory Usage: Configurable from 35,000 to 85,000 bits
- Hash Functions: Tested range from 5 to 9
- False Positive Rate: Varies based on configuration

### Optimization Points

- Optimal Filter Size (M): 67,096 bits
- Optimal Hash Functions (K): 7
- Achieved False Positive Rate: ~1%

## Theory

The theoretical false positive probability for a Bloom Filter is:

$P(false\ positive) = (1 - e^{-kn/m})^k$

where:

- k = number of hash functions
- n = number of inserted elements
- m = size of the filter in bits

## Contributing

Feel free to submit issues and enhancement requests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
