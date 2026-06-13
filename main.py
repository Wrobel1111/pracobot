#!/usr/bin/python3.13

from __future__ import annotations

import os
from dotenv import load_dotenv, dotenv_values
import json
import urllib.request

from datasources import PoznanMJO, PoznanUW


def main():
	BIP_tuple = (
		PoznanMJO.PoznanMJODataSource(),
		PoznanUW.PoznanUWDataSource()
		)
	
	offers_set = set()
	offers_set.add(BIP_tuple[0].fetch_offers())

	
	

if __name__ == "__main__":
	main()

