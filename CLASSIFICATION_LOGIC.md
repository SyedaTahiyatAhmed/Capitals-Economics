# Coastal Capital Classification Logic

## Overview
Capital cities are classified as coastal or non-coastal based on distance from coastline, port facilities, and geographic context.

## Classification Rules

### 1. Island Nations
- **Coastal** if distance < 15km (island capitals are inherently coastal)
- **Non-coastal** if distance ≥ 15km (inland on a large island)

### 2. Landlocked Countries
- **Always non-coastal** (no ocean access)

### 3. Distance-Based Classification

#### Direct Coastal Access (0-15km)
- **Coastal** - Close enough to be functionally coastal
- Enhanced classification if has major international seaport

#### Near-Coastal (15-50km)
- **Coastal** if has major port facilities with ocean access
- **Non-coastal** if only river port (not true ocean access)
- **Non-coastal** if no significant port infrastructure

#### Moderate Distance (50-150km)
- **Coastal** only if maintains significant port infrastructure with ocean access via waterways
- **Non-coastal** otherwise (clearly inland)

#### Far Inland (150km+)
- **Always non-coastal** (definitively inland)

## Key Factors

1. **Primary**: Distance from coastline
2. **Secondary**: Presence of major international seaport
3. **Context**: Island status, landlocked status, river vs ocean ports

## Port Distinction

- **Major Port Capitals**: Cities with significant international ocean ports (can extend coastal classification to ~150km if connected via waterways)
- **River Port Capitals**: Cities with river access but no true ocean ports (not considered coastal beyond 15km)
