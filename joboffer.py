from dataclasses import dataclass
import datetime as dt

@dataclass(frozen=True)
class JobOffer:
	source: str #TODO: zmienić na klasy
	offer_id: str
	title: str
	organization: str
	published_at: dt.date
	deadline_at: dt.date
	url: str