import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

from experta import *

class Symptom(Fact):
    pass

class Diagnosis(Fact):
    pass

class MedicalExpertSystem(KnowledgeEngine):

    @Rule(
        Symptom(fever=True),
        Symptom(cough=True),
        Symptom(fatigue=True)
    )
    def flu(self):
        print("\n✅ Patient may have FLU.")

    @Rule(
        Symptom(headache=True),
        Symptom(nausea=True)
    )
    def migraine(self):
        print("\n✅ Patient may have MIGRAINE.")

    @Rule(
        NOT(
            OR(
                AND(
                    Symptom(fever=True),
                    Symptom(cough=True),
                    Symptom(fatigue=True)
                ),
                AND(
                    Symptom(headache=True),
                    Symptom(nausea=True)
                )
            )
        ),
        salience=-1
    )
    def unknown(self):
        print("\n❌ No disease detected.")