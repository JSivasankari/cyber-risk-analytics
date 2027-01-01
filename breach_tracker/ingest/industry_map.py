<<<<<<< HEAD
"""Maps a breach's domain to an industry (exact label match)."""
=======
"""Maps a breach's domain to an industry (first keyword match wins)."""
>>>>>>> df68a00172aae6de9cc68fef04741d09287882ff

DOMAIN_INDUSTRY = {
    # Social media
    "linkedin": "Social Media", "facebook": "Social Media",
    "twitter": "Social Media", "instagram": "Social Media",
    "myspace": "Social Media", "tumblr": "Social Media",
    "snapchat": "Social Media", "reddit": "Social Media",
    # Software / cloud
    "adobe": "Software/Tech", "microsoft": "Software/Tech",
    "canva": "Software/Tech", "dropbox": "Cloud Storage",
    "lastpass": "Cloud Storage", "slack": "Software/Tech",
    # E-commerce
    "ebay": "E-Commerce", "amazon": "E-Commerce",
    "shopify": "E-Commerce", "etsy": "E-Commerce",
    # Email / telecom
    "yahoo": "Email/Telecom", "hotmail": "Email/Telecom",
    "aol": "Email/Telecom", "att": "Email/Telecom",
    # Gaming
    "zynga": "Gaming", "steam": "Gaming", "sony": "Gaming",
    "minecraft": "Gaming", "epicgames": "Gaming",
    # Finance
    "paypal": "Finance", "capitalone": "Finance",
    "equifax": "Finance", "experian": "Finance",
    # Healthcare
    "optum": "Healthcare", "anthem": "Healthcare",
    "labcorp": "Healthcare",
    # Education
    "chegg": "Education", "coursera": "Education",
}


def map_industry(domain: str) -> str:
<<<<<<< HEAD
    """Match a whole domain label (not a substring), else 'Other'."""
    labels = str(domain).lower().split(".")[:-1]
    return next((DOMAIN_INDUSTRY[x] for x in labels if x in DOMAIN_INDUSTRY),
                "Other")
=======
    """Return the industry for a domain, or 'Other' if unknown."""
    d = str(domain).lower()
    for key, industry in DOMAIN_INDUSTRY.items():
        if key in d:
            return industry
    return "Other"
>>>>>>> df68a00172aae6de9cc68fef04741d09287882ff
