#!/usr/bin/python3.13

from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv, dotenv_values
import json
import urllib.request

from datasources import PoznanMJO, PoznanUW

@dataclass
class JobOffer:
	source: str #TODO: zmienić na klasy
	offer_id: str
	title: str
	organization: str
	published_at: str
	deadline_at: str
	url: str


def main():
	BIP_tuple = (
		PoznanMJO.PoznanMJODataSource(),
		PoznanUW.PoznanUWDataSource()
		)
	print(BIP_tuple[0].fetch_offers())

	
	

if __name__ == "__main__":
	main()

