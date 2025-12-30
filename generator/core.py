# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import uuid

class UuidGenerator:
    @staticmethod
    def generate(version=4, count=1):
        uuids = []
        for _ in range(count):
            if version == 4:
                uuids.append(str(uuid.uuid4()))
            elif version == 1:
                uuids.append(str(uuid.uuid1()))
            else:
                raise ValueError("Unsupported UUID version. Only v1 and v4 are supported.")
        return uuids

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
