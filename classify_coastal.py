#!/usr/bin/env python3
"""
Classify capital cities as coastal or non-coastal based on:
1. Distance from coastline
2. Port facilities
3. Island status
4. Geographic context
"""

import csv
import os
from typing import Dict, Tuple

# Known major port cities (capitals with significant international ports)
MAJOR_PORT_CAPITALS = {
    'Abu Dhabi', 'Accra', 'Algiers', 'Amsterdam', 'Apia', 'Athens', 'Baku',
    'Bandar Seri Begawan', 'Bangkok', 'Banjul', 'Basseterre', 'Beirut',
    'Belmopan', 'Bissau', 'Bridgetown', 'Buenos Aires', 'Cairo', 'Caracas',
    'Castries', 'Cayenne', 'Colombo', 'Conakry', 'Copenhagen', 'Dakar',
    'Dar es Salaam', 'Dhaka', 'Dili', 'Djibouti', 'Doha', 'Dublin', 'Freetown',
    'Georgetown', 'Hamilton', 'Havana', 'Helsinki', 'Honiara', 'Jakarta',
    'Jamestown', 'Kingston', 'Kingstown', 'Kuala Lumpur', 'Kuwait City',
    'Libreville', 'Lima', 'Lisbon', 'London', 'Luanda', 'Malabo', 'Malé',
    'Managua', 'Manama', 'Manila', 'Maputo', 'Mogadishu', 'Monaco', 'Monrovia',
    'Montevideo', 'Moroni', 'Muscat', 'Nassau', 'Nicosia', 'Nouakchott',
    'Oranjestad', 'Oslo', 'Pago Pago', 'Panama City', 'Paramaribo', 'Phnom Penh',
    'Plymouth', 'Port Louis', 'Port Moresby', 'Port of Spain', 'Port-au-Prince',
    'Porto-Novo', 'Praia', 'Pyongyang', 'Rabat', 'Reykjavik', 'Riga', 'Roseau',
    'Saint George\'s', 'San Juan', 'Santo Domingo', 'São Tomé', 'Seoul',
    'Singapore', 'Stockholm', 'Suva', 'Taipei', 'Tallinn', 'The Valley',
    'Tokyo', 'Tripoli', 'Tunis', 'Valletta', 'Victoria', 'Willemstad',
    'Yaoundé', 'Lomé'
}

# Capitals near water bodies but not truly coastal
RIVER_PORT_CAPITALS = {
    'Baghdad', 'Belgrade', 'Bratislava', 'Brazzaville', 'Brussels', 'Bucharest',
    'Budapest', 'Kinshasa', 'London', 'Paris', 'Phnom Penh', 'Prague',
    'Vienna', 'Warsaw', 'Washington D.C.', 'Yangon'
}


def classify_capital(row: Dict) -> Tuple[int, str]:
    """
    Classify a capital as coastal (1) or non-coastal (0) with reasoning.

    Args:
        row: Dictionary containing capital information

    Returns:
        Tuple of (is_coastal, reasoning)
    """
    capital = row['Their capitals']
    distance = row['distance_from_coastline']
    is_island = int(row['is_island']) if row['is_island'] else 0
    is_landlocked = int(row['is_landlocked']) if row['is_landlocked'] else 0
    country = row['country name']

    # Handle missing data
    if not capital or not distance:
        return 0, f"Missing data for {country}. Cannot classify without distance information."

    try:
        distance_km = float(distance)
    except ValueError:
        return 0, f"Invalid distance data for {capital}. Cannot classify."

    # Classification logic

    # 1. Island nations - capitals are almost always coastal
    if is_island == 1:
        if distance_km < 15:
            return 1, f"{capital} is on an island nation with distance {distance_km:.1f}km from coast. Island capitals are inherently coastal."
        else:
            return 0, f"{capital} is on an island but {distance_km:.1f}km from coast, indicating it's inland on a large island."

    # 2. Landlocked countries - cannot be coastal
    if is_landlocked == 1:
        return 0, f"{capital} is in landlocked {country}. No access to ocean."

    # 3. Direct coastal access (0-15km)
    if distance_km < 15:
        if capital in MAJOR_PORT_CAPITALS:
            return 1, f"{capital} is {distance_km:.1f}km from coast and has a major international seaport. Clearly coastal."
        else:
            return 1, f"{capital} is only {distance_km:.1f}km from the ocean. Considered coastal due to proximity."

    # 4. Near-coastal (15-50km)
    elif distance_km < 50:
        if capital in MAJOR_PORT_CAPITALS:
            return 1, f"{capital} is {distance_km:.1f}km from coast but has major port facilities with ocean access. Functionally coastal."
        elif capital in RIVER_PORT_CAPITALS:
            return 0, f"{capital} is {distance_km:.1f}km from coast. While it has river port access, it's not truly coastal."
        else:
            return 0, f"{capital} is {distance_km:.1f}km from coast. Too far inland to be considered coastal."

    # 5. Moderate distance (50-150km)
    elif distance_km < 150:
        if capital in MAJOR_PORT_CAPITALS:
            return 1, f"{capital} is {distance_km:.1f}km from coast but maintains significant port infrastructure with ocean access via waterways."
        else:
            return 0, f"{capital} is {distance_km:.1f}km from coast. Clearly inland, not coastal."

    # 6. Far inland (150km+)
    else:
        return 0, f"{capital} is {distance_km:.1f}km from the nearest coastline. Definitively inland/non-coastal."


def main():
    input_file = 'countries.csv'
    output_file = 'countries.csv'
    reasoning_file = 'coastal_classification_reasoning.txt'

    # Read the CSV
    rows = []
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames

        # Add new field if not present
        if 'is_coastal_guess' not in fieldnames:
            fieldnames = list(fieldnames) + ['is_coastal_guess']

        for row in reader:
            rows.append(row)

    # Classify each capital and generate reasoning
    reasoning_lines = []
    reasoning_lines.append("=" * 80)
    reasoning_lines.append("COASTAL CAPITAL CLASSIFICATION REASONING")
    reasoning_lines.append("=" * 80)
    reasoning_lines.append("")
    reasoning_lines.append("Classification Criteria:")
    reasoning_lines.append("- Distance from coastline (primary factor)")
    reasoning_lines.append("- Presence of international seaport")
    reasoning_lines.append("- Island nation status")
    reasoning_lines.append("- Landlocked country status")
    reasoning_lines.append("- Geographic context and water access")
    reasoning_lines.append("")
    reasoning_lines.append("Thresholds:")
    reasoning_lines.append("- 0-15km: Generally coastal")
    reasoning_lines.append("- 15-50km: Coastal only if major port facilities")
    reasoning_lines.append("- 50-150km: Rarely coastal (only with significant port infrastructure)")
    reasoning_lines.append("- 150km+: Non-coastal")
    reasoning_lines.append("")
    reasoning_lines.append("=" * 80)
    reasoning_lines.append("")

    coastal_count = 0
    non_coastal_count = 0

    # assign capitals
    for row in rows:
        is_coastal, reasoning = classify_capital(row)
        row['is_coastal_guess'] = is_coastal

        if is_coastal:
            coastal_count += 1
        else:
            non_coastal_count += 1

        # Add to reasoning document
        country = row['country name']
        capital = row['Their capitals']

        reasoning_lines.append(f"Country: {country}")
        reasoning_lines.append(f"Capital: {capital}")
        reasoning_lines.append(f"Classification: {'COASTAL' if is_coastal else 'NON-COASTAL'}")
        reasoning_lines.append(f"Reasoning: {reasoning}")
        reasoning_lines.append("-" * 80)
        reasoning_lines.append("")

    # Write summary
    reasoning_lines.append("=" * 80)
    reasoning_lines.append("SUMMARY")
    reasoning_lines.append("=" * 80)
    reasoning_lines.append(f"Total capitals classified: {len(rows)}")
    reasoning_lines.append(f"Coastal capitals: {coastal_count}")
    reasoning_lines.append(f"Non-coastal capitals: {non_coastal_count}")
    reasoning_lines.append(f"Percentage coastal: {coastal_count/len(rows)*100:.1f}%")
    reasoning_lines.append("")

    # Write updated CSV
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    # Write reasoning document
    with open(reasoning_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(reasoning_lines))

    print(f"✓ Classification complete!")
    print(f"✓ Updated CSV: {output_file}")
    print(f"✓ Reasoning document: {reasoning_file}")
    print(f"✓ Coastal: {coastal_count}, Non-coastal: {non_coastal_count}")


if __name__ == '__main__':
    main()
