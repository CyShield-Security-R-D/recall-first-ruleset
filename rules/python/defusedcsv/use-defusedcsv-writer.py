import csv


def dump_members(members, destination):
    with open(destination, "w", newline="") as fh:
        # ruleid: vygl.python.defusedcsv.use-defusedcsv-writer
        sheet = csv.writer(fh, delimiter=";")
        for member in members:
            sheet.writerow([member.email, member.display_name])


def dump_payments(payments, stream):
    # ruleid: vygl.python.defusedcsv.use-defusedcsv-writer
    sheet = csv.DictWriter(stream, fieldnames=["payer", "reference", "total"])
    sheet.writeheader()
    sheet.writerows(payments)


def load_members(source):
    with open(source, newline="") as fh:
        # ok: vygl.python.defusedcsv.use-defusedcsv-writer
        return list(csv.reader(fh, delimiter=";"))


import defusedcsv as csv


def dump_members_hardened(members, stream):
    # ok: vygl.python.defusedcsv.use-defusedcsv-writer
    sheet = csv.writer(stream)
    for member in members:
        sheet.writerow([member.email, member.display_name])


def dump_payments_hardened(payments, stream):
    # ok: vygl.python.defusedcsv.use-defusedcsv-writer
    sheet = csv.DictWriter(stream, fieldnames=["payer", "total"])
    sheet.writerows(payments)
