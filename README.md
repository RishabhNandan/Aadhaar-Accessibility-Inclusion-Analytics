# Aadhaar Accessibility & Inclusion Analytics

An interactive, privacy-aware, geo-spatial decision support system for analyzing Aadhaar accessibility and inclusion metrics across Indian states and districts.

## Overview

This project provides comprehensive analytics and visualization tools for understanding Aadhaar adoption, accessibility patterns, and inclusion metrics across India. It leverages demographic data, biometric usage statistics, and enrollment information to generate actionable insights for policy makers and stakeholders.

## Key Features

- **Interactive Dashboard**: Built with Streamlit for real-time data exploration
- **Geo-spatial Analysis**: Visualization using geographic data with state and district boundaries
- **Privacy-Aware**: Differential privacy implementation for sensitive data protection
- **Multi-dimensional Analytics**: 
  - Demographics updates tracking
  - Biometric usage analytics
  - Enrollment patterns analysis
  - Risk assessment for accessibility gaps
- **Decision Support**: Tools for identifying inclusion and accessibility bottlenecks

## Project Structure

```
aadhaar-accessibility-inclusion-analytics/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── core/
│   ├── data_loader.py             # Data loading and database management
│   ├── dp_engine.py               # Differential privacy implementation
│   ├── geo_engine.py              # Geo-spatial analysis engine
│   └── risk_engine.py             # Risk assessment and analysis
├── data/
│   └── aadhaar_data.db            # SQLite database with Aadhaar metrics
├── notebooks/
│   └── bihar_inclusion_ai.ipynb   # Jupyter notebook for Bihar analysis
└── shapefiles/
    └── gadm41_IND_2.*             # Geographic boundary data (GADM)
```

### Core Modules

- **data_loader.py**: Manages data loading from SQLite database, handles data initialization and caching
- **dp_engine.py**: Implements differential privacy mechanisms for data protection
- **geo_engine.py**: Performs geo-spatial analysis and mapping operations
- **risk_engine.py**: Calculates accessibility risk metrics and inclusion indices

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/RishabhNandan/Aadhaar-Accessibility-Inclusion-Analytics.git
   cd Aadhaar-Accessibility-Inclusion-Analytics
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Dashboard

Start the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will open in your default browser at `http://localhost:8501`

### Features in the Dashboard

1. **State Selection**: Choose a state from the sidebar to filter data
2. **Data Visualization**: Interactive charts and maps showing:
   - Demographic updates by district
   - Biometric usage patterns
   - Enrollment trends
3. **Geo-spatial Mapping**: Visual representation of metrics on district boundaries
4. **Analytics & Insights**: Key metrics and accessibility indicators

### Using the Jupyter Notebook

Explore detailed Bihar-specific analysis:

```bash
jupyter notebook notebooks/bihar_inclusion_ai.ipynb
```

## Data

The project includes sample data for demonstration purposes:

- **Sample States**: Uttar Pradesh, Bihar, and other Indian states
- **Sample Districts**: Multiple districts per state with metrics
- **Metrics Tracked**:
  - Demographic updates
  - Biometric usage
  - Enrollment numbers

### Database

Data is stored in SQLite format (`data/aadhaar_data.db`) with the following tables:

- `demographics`: Demographic update statistics
- `biometric_usage`: Biometric authentication usage data
- `enrollments`: New enrollment statistics

## Privacy & Security

This project implements **differential privacy** mechanisms to protect sensitive Aadhaar-related data:

- Noise injection for sensitive metrics
- Privacy budgeting
- Secure data aggregation

See `core/dp_engine.py` for implementation details.

## Dependencies

- **streamlit**: Interactive web framework
- **pandas**: Data manipulation and analysis
- **geopandas**: Geo-spatial data handling
- **matplotlib**: Data visualization
- **sqlite3**: Built-in database support

See `requirements.txt` for complete list.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact & Support

For questions, suggestions, or support, please:
- Open an issue on GitHub
- Contact the project maintainer

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Geographic data from [GADM](https://gadm.org/)
- Inspired by open data initiatives for accessibility and inclusion

## Repository

- **GitHub**: [Aadhaar-Accessibility-Inclusion-Analytics](https://github.com/RishabhNandan/Aadhaar-Accessibility-Inclusion-Analytics)

---

**Last Updated**: April 2026

**Status**: Active Development
