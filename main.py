#!/usr/bin/python3.13

from __future__ import annotations

import os
from dotenv import load_dotenv, dotenv_values
import json
import urllib.request

from datasources import PoznanMJO, PoznanUM, PoznanUW


def main():
	#Zbiór wszystkich źródeł danych
	BIP_tuple = (
		PoznanMJO.PoznanMJODataSource(),
		PoznanUM.PoznanUMDataSource(),
		PoznanUW.PoznanUWDataSource()
		)
	
	#Zestaw wszystkich znalezionych ofert
	offers_set = set()
	for source in BIP_tuple:
		offers_set.update(source.fetch_offers())

	for offer in offers_set:
		print(offer.url)
	

if __name__ == "__main__":
	main()
