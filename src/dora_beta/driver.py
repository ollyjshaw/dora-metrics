from datetime import datetime, timezone
from dataclasses import dataclass
import os

import gitlab
from dateutil.parser import parse
from dataclass_csv import DataclassWriter


def earliest_commit(commits):
    """Extract the earliest commit date from a list of commits."""
    dates = [parse(commit.committed_date) for commit in commits]
    return min(dates)


@dataclass
class RepoInfo:
    """Configuration for a repository to analyze."""

    id: int
    name: str
    release_analogue_branch: str


@dataclass
class ReleaseInfo:
    """Metrics for a single release/merge request."""

    id: int
    merged_at: datetime
    first_commit: datetime
    lead_time: int
    time_since_last: int


def repo_info(id, name, release_analogue_branch="master"):
    """Create a RepoInfo instance for a given repository."""
    return RepoInfo(id, name, release_analogue_branch)


def main():
    """Fetch merge request metrics from GitLab and export to CSV files."""
    # Authenticate with GitLab instance
    gl = gitlab.Gitlab(
        url="https://whereever.gitlab.is.com/",
        private_token=os.environ["PRIVATE_GITLAB_TOKEN"],
    )
    gl.auth()

    # Configure repositories to analyze
    vehicle = repo_info(789, "space")
    shop = repo_info(33, "shop")
    projects = [vehicle, shop]

    for repo in projects:
        print(f"looking at {repo.name}")
        project = gl.projects.get(repo.id)
        last_release = datetime.now(timezone.utc)

        # Fetch all merged merge requests for the release branch
        mrs = project.mergerequests.list(
            state="merged",
            target_branch=repo.release_analogue_branch,
            scope="all",
            iterator=True,
            updated_after="2023-10-25 09:43:06.174660",
        )

        # Sort by merge date (newest first) to calculate time between releases
        mrs_sorted = sorted(mrs, key=lambda x: parse(x.merged_at), reverse=True)
        releases = []

        for mr in mrs_sorted:
            merged_at = parse(mr.merged_at)
            diff = last_release - merged_at
            last_release = merged_at

            # Calculate lead time and time since last release
            first_commit = earliest_commit(mr.commits())
            lead_time = merged_at - first_commit

            print(f"mr-{mr.iid} ", end=" ")
            release = ReleaseInfo(
                mr.iid,
                merged_at=merged_at,
                first_commit=first_commit,
                lead_time=lead_time.days,
                time_since_last=diff.days,
            )
            releases.append(release)

        # Sort chronologically for CSV output
        releases = sorted(releases, key=lambda x: x.merged_at)
        print("\n------")
        print("writing file")

        # Write release metrics to CSV file
        with open(f"{repo.name}.csv", "w") as f:
            w = DataclassWriter(f, releases, ReleaseInfo)
            w.write()
        print(f"done with {repo.name}")


if __name__ == "__main__":
    main()
