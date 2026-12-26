"""Pure reference policy for one lost placement. No live dispatch or approvals."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Readback:
    # Populate from the active, complete, current document, never a model assertion.
    document: str
    revision: str
    complete: bool
    matches: tuple  # tuples (library id, unit, identity_confirmed) for one reference
    pending: bool = False


def recover(document,lib_id,unit,tools,observation=None):
    """Unknown outcome is distinct from confirmed absence."""
    if observation is None:
        return "inspect" if "kicad_sch_get_symbols" in tools else "blocked"
    if (observation.document!=document or not observation.complete or
            not observation.revision or observation.pending):
        return "blocked"
    if not observation.matches:
        return "preview" if "kicad_sch_place_symbol_from_library" in tools else "blocked"
    if observation.matches==((lib_id,unit,True),):
        return "preserve"
    # Includes multi-unit devices and collisions. Do not infer physical identity.
    return "blocked"


def commit_gate(preview,current,requested,available,authorized,verified=False):
    """Only a trusted controller may produce preview/current tuples.

    Tuple fields are logical workspace, revision, canonical action (including arguments),
    and preflight success. This is a predicate for testing, not a concurrency lock.
    """
    if not preview or not current or not authorized or not verified or requested not in available:
        return False
    doc,revision,action,ok=preview
    return bool(doc and revision and action and ok and current==(doc,revision,action,True)
                and requested==action[0])


def checkpoint(complete,expected,observed,prior_preserved,report_current):
    if not complete or observed is None:
        return "insufficient_evidence"
    if not prior_preserved:
        return "collateral_change"
    normalize=lambda g:{k:sorted(v) for k,v in g.items()}
    if normalize(expected)!=normalize(observed):
        return "connectivity_mismatch"
    return "connectivity_verified" if report_current else "checks_pending"
