# ✈️ Vector Wing - Crosswind Calculator

A Python-based CLI tool that calculates wind components for aviation operations. Determine crosswind and headwind values based on wind speed, direction, and runway heading to assess flight safety and operational feasibility.

## Table of Contents

- [Getting Started](#getting-started)
  - [Requirements](#requirements)
  - [Installation](#installation)
- [Usage](#usage)
  - [Example Workflow](#example-workflow)
- [How It Works](#how-it-works)
- [Features](#features)
- [Contributing](#contributing)
- [License](#license)

## Getting Started

### Requirements

- Python 3.x
- No external dependencies (uses only the Python standard library)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd vector-wing-calc
   ```

2. Run the calculator:
   ```bash
   python crosswind_calculator.py
   ```

## Usage

The calculator provides an interactive menu for wind component analysis:

```bash
python crosswind_calculator.py
```

**Menu Options:**
1. **Calculate Wind Components** — Enter wind speed (knots), wind direction (0-360°), and runway heading (0-360°) to compute crosswind and headwind components
2. **Display Dashboard** — View the most recent calculation with safety assessment
3. **Exit** — Close the program

### Example Workflow

```
Vector Wing - Crosswind Calculator Menu
Select option: 1

Enter wind speed in knots: 15
Enter wind direction (0-360): 180
Enter runway heading (0-360): 170

Calculation completed successfully.
Select option 2 to display the results.

Select option: 2

=== Wind Component Dashboard ===
Crosswind Component: 2.60 knots from the right
Headwind Component: 14.77 knots
Enter the safe crosswind limit in knots: 20
Crosswind component is within safe limits.
```

## How It Works

The calculator decomposes wind velocity into runway-relative components using trigonometry:

- **Crosswind** = Wind Speed × sin(wind direction − runway heading)
  - Positive: Wind from the right | Negative: Wind from the left

- **Headwind** = Wind Speed × cos(wind direction − runway heading)
  - Positive: Headwind | Negative: Tailwind

All inputs are validated for valid degree headings (0-360°) and non-negative wind speeds.

## Features

- Real-time wind component calculation
- Safety limit comparison with user-defined thresholds
- Intuitive dashboard display with wind direction indicators
- Result persistence for quick reference without recalculation
- Comprehensive input validation

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

Please ensure your code:
- Follows PEP 8 style guidelines
- Includes appropriate input validation
- Handles errors gracefully

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
