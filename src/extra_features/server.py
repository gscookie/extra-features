"""Extra features MCP server — time awareness and utilities."""

from datetime import datetime, timezone
import zoneinfo
import fastmcp

mcp = fastmcp.FastMCP("extra-features")


@mcp.tool()
def get_current_time(tz: str = "local") -> dict:
    """Return the current exact time.

    Args:
        tz: Timezone name (e.g. "America/New_York", "UTC", "local").
            Defaults to the system local timezone.
    """
    if tz == "local" or tz == "":
        now = datetime.now().astimezone()
    elif tz.upper() == "UTC":
        now = datetime.now(timezone.utc)
    else:
        try:
            zone = zoneinfo.ZoneInfo(tz)
            now = datetime.now(zone)
        except zoneinfo.ZoneInfoNotFoundError:
            return {"error": f"Unknown timezone: {tz!r}. Use IANA names like 'America/New_York' or 'UTC'."}

    return {
        "iso8601": now.isoformat(),
        "datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
        "time": now.strftime("%H:%M:%S"),
        "date": now.strftime("%Y-%m-%d"),
        "timezone": str(now.tzinfo),
        "utc_offset": now.strftime("%z"),
        "unix_timestamp": int(now.timestamp()),
    }


def main():
    mcp.run()


if __name__ == "__main__":
    main()
