
from datetime import datetime, timezone

from extensions import db


class Analysis(db.Model):

    __tablename__ = "analyses"

    id = db.Column(db.Integer, primary_key=True)

    job_title = db.Column(
        db.String(150),
        nullable=False
    )

    company_name = db.Column(
        db.String(150),
        nullable=False
    )

    recruiter_email = db.Column(
        db.String(255),
        nullable=True
    )

    job_description = db.Column(
        db.Text,
        nullable=False
    )

    risk_score = db.Column(
        db.Integer,
        nullable=False
    )

    risk_level = db.Column(
        db.String(20),
        nullable=False
    )

    warning_signs = db.Column(
        db.JSON,
        nullable=False
    )

    explanations = db.Column(
        db.JSON,
        nullable=False
    )

    recommendations = db.Column(
        db.JSON,
        nullable=False
    )

    detected_keywords = db.Column(
        db.JSON,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    def to_dict(self):

        return {
            "analysis_id": self.id,
            "job_title": self.job_title,
            "company_name": self.company_name,
            "recruiter_email": self.recruiter_email,
            "risk_score": self.risk_score,
            "risk_level": self.risk_level,
            "warning_signs": self.warning_signs,
            "explanations": self.explanations,
            "recommendations": self.recommendations,
            "detected_keywords": self.detected_keywords,
            "created_at": self.created_at.isoformat()
        }
