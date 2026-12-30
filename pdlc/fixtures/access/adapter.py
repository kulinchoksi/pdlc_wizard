"""Synthetic excerpt from the existing service desk worker. No runtime supplied."""


def deliver(ticket, directory, audit):
    if ticket.status != "approved":
        return
    if ticket.action == "grant":
        directory.assign(ticket.subject_ref, ticket.role)
    elif ticket.action == "revoke":
        directory.remove(ticket.subject_ref, ticket.role)
    else:
        raise ValueError("Unknown action")
    audit.append(ticket.reference, ticket.action, ticket.role)
    ticket.mark_complete()
