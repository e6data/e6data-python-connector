from typing import Final
import pytz

TIME_ZONES = {
    "+12:00": ["Pacific/Kwajalein", "Pacific/Wallis", "Pacific/Funafuti", "Pacific/Nauru", "Kwajalein", "Pacific/Wake",
               "Pacific/Norfolk", "Pacific/Tarawa", "Asia/Kamchatka", "Etc/GMT-12", "Asia/Anadyr", "Pacific/Majuro", ],
    "+14:00": ["Pacific/Kiritimati", "Etc/GMT-14", ],
    "UTC": ["UTC"],
    "-01:00": ["Etc/GMT+1", "Atlantic/Cape_Verde", "Atlantic/Azores", "America/Scoresbysund", ],
    "-03:00": ["Chile/Continental", "America/Miquelon", "America/Argentina/Catamarca", "America/Argentina/Cordoba",
               "America/Araguaina", "America/Argentina/Salta", "Etc/GMT+3", "America/Montevideo", "Brazil/East",
               "America/Argentina/Mendoza", "America/Argentina/Rio_Gallegos", "America/Catamarca", "America/Godthab",
               "America/Cordoba", "America/Sao_Paulo", "America/Argentina/Jujuy", "America/Cayenne", "America/Recife",
               "America/Buenos_Aires", "America/Paramaribo", "America/Mendoza", "America/Santarem", "America/Asuncion",
               "America/Maceio", "Atlantic/Stanley", "Antarctica/Rothera", "America/Argentina/San_Luis",
               "America/Santiago", "America/Argentina/Ushuaia", "Antarctica/Palmer", "America/Punta_Arenas",
               "America/Fortaleza", "America/Argentina/La_Rioja", "America/Belem", "America/Jujuy", "America/Bahia",
               "America/Argentina/San_Juan", "America/Argentina/ComodRivadavia", "America/Argentina/Tucuman",
               "America/Nuuk", "America/Rosario", "America/Argentina/Buenos_Aires", ],
    "-09:00": ["Etc/GMT+9", "US/Alaska", "America/Juneau", "America/Metlakatla", "Pacific/Gambier", "America/Yakutat",
               "America/Sitka", "SystemV/YST9", "America/Anchorage", "America/Nome", "SystemV/YST9YDT", ],
    "-07:00": ["Canada/Yukon", "Etc/GMT+7", "US/Arizona", "Mexico/BajaSur", "America/Dawson_Creek", "America/Denver",
               "America/Yellowknife", "America/Inuvik", "America/Mazatlan", "SystemV/MST7", "America/Boise",
               "America/Dawson", "MST7MDT", "America/Chihuahua", "America/Ojinaga", "US/Mountain", "America/Creston",
               "America/Edmonton", "America/Hermosillo", "Canada/Mountain", "America/Cambridge_Bay", "Navajo",
               "America/Phoenix", "America/Whitehorse", "SystemV/MST7MDT", "America/Fort_Nelson", "America/Shiprock", ],
    "-05:00": ["America/Panama", "America/Indiana/Petersburg", "America/Eirunepe", "America/Grand_Turk", "Cuba",
               "Etc/GMT+5", "Pacific/Easter", "America/Fort_Wayne", "America/Havana", "America/Porto_Acre",
               "US/Michigan", "America/Louisville", "America/Guayaquil", "America/Indiana/Vevay",
               "America/Indiana/Vincennes", "America/Indianapolis", "America/Iqaluit", "America/Kentucky/Louisville",
               "EST5EDT", "America/Nassau", "America/Jamaica", "America/Atikokan", "America/Kentucky/Monticello",
               "America/Coral_Harbour", "America/Cayman", "Chile/EasterIsland", "America/Indiana/Indianapolis",
               "America/Thunder_Bay", "America/Indiana/Marengo", "America/Bogota", "SystemV/EST5", "US/Eastern",
               "Canada/Eastern", "America/Port-au-Prince", "America/Nipigon", "Brazil/Acre", "US/East-Indiana",
               "America/Cancun", "America/Lima", "America/Rio_Branco", "America/Detroit", "Jamaica",
               "America/Pangnirtung", "America/Montreal", "America/Indiana/Winamac", "America/New_York",
               "America/Toronto", "SystemV/EST5EDT", ],
    "+03:00": ["Asia/Aden", "Africa/Nairobi", "Europe/Istanbul", "Etc/GMT-3", "Indian/Comoro", "Antarctica/Syowa",
               "Africa/Mogadishu", "Africa/Asmera", "Asia/Istanbul", "Europe/Moscow", "Africa/Djibouti",
               "Europe/Simferopol", "Africa/Asmara", "Asia/Baghdad", "Africa/Dar_es_Salaam", "Africa/Addis_Ababa",
               "Asia/Riyadh", "Asia/Kuwait", "Europe/Kirov", "Africa/Kampala", "Europe/Minsk", "Asia/Qatar",
               "Asia/Bahrain", "Indian/Antananarivo", "Indian/Mayotte", "Europe/Volgograd", "Turkey", "W-SU", ],
    "+01:00": ["Europe/Brussels", "Europe/Warsaw", "CET", "Etc/GMT-1", "Europe/Luxembourg", "Africa/Tunis",
               "Europe/Malta", "Europe/Busingen", "Africa/Malabo", "Europe/Skopje", "Europe/Sarajevo", "Africa/Lagos",
               "Europe/Rome", "Africa/Algiers", "Europe/Zurich", "Europe/Gibraltar", "Europe/Vaduz", "Europe/Ljubljana",
               "Europe/Berlin", "Europe/Stockholm", "Europe/Budapest", "Europe/Zagreb", "Europe/Paris",
               "Africa/Ndjamena", "Africa/Ceuta", "Europe/Prague", "Europe/Copenhagen", "Europe/Vienna",
               "Europe/Tirane", "MET", "Europe/Amsterdam", "Africa/Libreville", "Africa/El_Aaiun", "Europe/San_Marino",
               "Africa/Douala", "Africa/Brazzaville", "Africa/Porto-Novo", "Poland", "Europe/Andorra", "Europe/Oslo",
               "Europe/Podgorica", "Africa/Casablanca", "Africa/Luanda", "Atlantic/Jan_Mayen", "Africa/Kinshasa",
               "Europe/Madrid", "Africa/Bangui", "Europe/Belgrade", "Africa/Niamey", "Europe/Bratislava",
               "Arctic/Longyearbyen", "Europe/Vatican", "Europe/Monaco", ],
    "+04:30": ["Asia/Kabul", ],
    "+07:00": ["Asia/Pontianak", "Etc/GMT-7", "Asia/Phnom_Penh", "Asia/Novosibirsk", "Antarctica/Davis", "Asia/Tomsk",
               "Asia/Jakarta", "Asia/Barnaul", "Indian/Christmas", "Asia/Ho_Chi_Minh", "Asia/Hovd", "Asia/Bangkok",
               "Asia/Vientiane", "Asia/Novokuznetsk", "Asia/Krasnoyarsk", "Asia/Saigon", ],
    "+05:45": ["Asia/Kathmandu", "Asia/Katmandu", ],
    "+05:00": ["Asia/Aqtau", "Etc/GMT-5", "Asia/Samarkand", "Asia/Karachi", "Asia/Yekaterinburg", "Asia/Dushanbe",
               "Indian/Maldives", "Asia/Oral", "Asia/Tashkent", "Antarctica/Mawson", "Asia/Qyzylorda", "Asia/Aqtobe",
               "Asia/Ashkhabad", "Asia/Ashgabat", "Asia/Atyrau", "Indian/Kerguelen", ],
    "+06:30": ["Asia/Yangon", "Asia/Rangoon", "Indian/Cocos", ],
    "+10:00": ["Pacific/Yap", "Pacific/Port_Moresby", "Pacific/Chuuk", "Australia/Queensland", "Pacific/Guam",
               "Pacific/Truk", "Asia/Vladivostok", "Pacific/Saipan", "Antarctica/DumontDUrville", "Australia/Brisbane",
               "Etc/GMT-10", "Asia/Ust-Nera", "Australia/Lindeman", ],
    "+09:00": ["Etc/GMT-9", "Pacific/Palau", "Asia/Chita", "Asia/Dili", "Asia/Jayapura", "Asia/Yakutsk",
               "Asia/Pyongyang", "ROK", "Asia/Seoul", "Asia/Khandyga", "Japan", "Asia/Tokyo", ],
    "Z": ["UTC", "Europe/London", "GMT", "Etc/GMT-0", "Europe/Jersey", "Atlantic/St_Helena", "Europe/Guernsey",
          "Europe/Isle_of_Man", "Etc/GMT+0", "Africa/Banjul", "Etc/GMT", "Africa/Freetown", "GB-Eire", "Africa/Bamako",
          "GB", "Africa/Conakry", "Portugal", "Universal", "Africa/Sao_Tome", "Africa/Nouakchott", "Antarctica/Troll",
          "UTC", "Etc/Universal", "Atlantic/Faeroe", "Africa/Abidjan", "Eire", "Africa/Accra", "Atlantic/Faroe",
          "Etc/UCT", "GMT0", "Europe/Dublin", "Zulu", "Africa/Ouagadougou", "Atlantic/Reykjavik", "Atlantic/Madeira",
          "Etc/Zulu", "Iceland", "Europe/Lisbon", "Atlantic/Canary", "Africa/Lome", "Greenwich", "Europe/Belfast",
          "Etc/GMT0", "America/Danmarkshavn", "Africa/Dakar", "Africa/Bissau", "WET", "Etc/Greenwich",
          "Africa/Timbuktu", "UCT", "Africa/Monrovia", "Etc/UTC", ],
    "-11:00": ["Pacific/Pago_Pago", "Pacific/Samoa", "Pacific/Niue", "US/Samoa", "Etc/GMT+11", "Pacific/Midway", ],
    "-06:00": ["America/El_Salvador", "America/Guatemala", "America/Belize", "America/Managua", "America/Chicago",
               "America/Tegucigalpa", "Etc/GMT+6", "America/Regina", "Mexico/General", "America/Rankin_Inlet",
               "US/Central", "Pacific/Galapagos", "America/Rainy_River", "America/Swift_Current", "America/Costa_Rica",
               "America/Indiana/Knox", "America/North_Dakota/Beulah", "America/Monterrey", "SystemV/CST6",
               "America/North_Dakota/Center", "America/Indiana/Tell_City", "America/Mexico_City", "America/Matamoros",
               "CST6CDT", "America/Knox_IN", "America/Menominee", "America/Resolute", "Canada/Central",
               "America/Bahia_Banderas", "US/Indiana-Starke", "SystemV/CST6CDT", "America/Merida",
               "Canada/Saskatchewan", "America/North_Dakota/New_Salem", "America/Winnipeg", ],
    "-03:30": ["America/St_Johns", "Canada/Newfoundland", ],
    "+13:45": ["NZ-CHAT", "Pacific/Chatham", ],
    "+10:30": ["Australia/Yancowinna", "Australia/Adelaide", "Australia/Broken_Hill", "Australia/South", ],
    "+11:00": ["Australia/Hobart", "Australia/Tasmania", "Australia/ACT", "Pacific/Ponape", "Pacific/Bougainville",
               "Australia/Victoria", "Antarctica/Macquarie", "Antarctica/Casey", "Australia/Canberra",
               "Australia/Currie", "Australia/Lord_Howe", "Australia/NSW", "Pacific/Pohnpei", "Pacific/Efate",
               "Asia/Magadan", "Pacific/Kosrae", "Australia/Sydney", "Australia/LHI", "Asia/Sakhalin", "Pacific/Noumea",
               "Etc/GMT-11", "Asia/Srednekolymsk", "Australia/Melbourne", "Pacific/Guadalcanal", ],
    "+13:00": ["Pacific/Fakaofo", "Antarctica/McMurdo", "Pacific/Fiji", "Pacific/Enderbury", "NZ", "Pacific/Apia",
               "Antarctica/South_Pole", "Pacific/Kanton", "Pacific/Auckland", "Pacific/Tongatapu", "Etc/GMT-13", ],
    "-09:30": ["Pacific/Marquesas", ],
    "-08:00": ["Etc/GMT+8", "Canada/Pacific", "PST8PDT", "Pacific/Pitcairn", "Mexico/BajaNorte", "America/Tijuana",
               "SystemV/PST8", "America/Santa_Isabel", "America/Vancouver", "America/Ensenada", "SystemV/PST8PDT",
               "America/Los_Angeles", "US/Pacific", ],
    "-02:00": ["Etc/GMT+2", "America/Noronha", "Brazil/DeNoronha", "Atlantic/South_Georgia", ],
    "-04:00": ["America/Cuiaba", "America/Marigot", "Canada/Atlantic", "Etc/GMT+4", "America/Manaus",
               "America/St_Thomas", "America/Anguilla", "America/Barbados", "America/Curacao", "America/Guyana",
               "America/Martinique", "America/Puerto_Rico", "America/Port_of_Spain", "SystemV/AST4",
               "America/Kralendijk", "America/Antigua", "America/Moncton", "America/St_Vincent", "America/Dominica",
               "Atlantic/Bermuda", "Brazil/West", "America/Aruba", "America/Halifax", "America/La_Paz",
               "America/Blanc-Sablon", "America/Santo_Domingo", "America/Glace_Bay", "America/St_Barthelemy",
               "America/St_Lucia", "America/Montserrat", "America/Lower_Princes", "America/Thule", "America/Tortola",
               "America/Porto_Velho", "America/Campo_Grande", "America/Goose_Bay", "America/Virgin",
               "America/Boa_Vista", "America/Grenada", "America/St_Kitts", "America/Caracas", "America/Guadeloupe",
               "SystemV/AST4ADT", ],
    "+02:00": ["Africa/Cairo", "Africa/Mbabane", "Etc/GMT-2", "Europe/Zaporozhye", "Libya", "Africa/Kigali",
               "Africa/Tripoli", "Israel", "Europe/Kaliningrad", "Africa/Windhoek", "Europe/Bucharest",
               "Europe/Mariehamn", "Africa/Lubumbashi", "Europe/Tiraspol", "Europe/Chisinau", "Europe/Helsinki",
               "Asia/Beirut", "Asia/Tel_Aviv", "Europe/Sofia", "Africa/Gaborone", "Asia/Gaza", "Europe/Riga",
               "Africa/Maputo", "Asia/Damascus", "Europe/Uzhgorod", "Asia/Jerusalem", "Africa/Bujumbura", "Europe/Kiev",
               "Europe/Vilnius", "Africa/Maseru", "Africa/Blantyre", "Africa/Lusaka", "Africa/Harare", "Europe/Tallinn",
               "Africa/Khartoum", "Africa/Johannesburg", "Africa/Juba", "Asia/Nicosia", "Asia/Famagusta", "EET",
               "Asia/Hebron", "Egypt", "Asia/Amman", "Europe/Nicosia", "Europe/Athens", ],
    "+03:30": ["Iran", "Asia/Tehran", ],
    "+04:00": ["Asia/Yerevan", "Etc/GMT-4", "Asia/Dubai", "Indian/Reunion", "Indian/Mauritius", "Europe/Saratov",
               "Europe/Samara", "Indian/Mahe", "Asia/Baku", "Asia/Muscat", "Europe/Astrakhan", "Asia/Tbilisi",
               "Europe/Ulyanovsk", ],
    "+06:00": ["Asia/Kashgar", "Etc/GMT-6", "Asia/Almaty", "Asia/Dacca", "Asia/Omsk", "Asia/Dhaka", "Indian/Chagos",
               "Asia/Qostanay", "Asia/Bishkek", "Antarctica/Vostok", "Asia/Urumqi", "Asia/Thimbu", "Asia/Thimphu", ],
    "+08:45": ["Australia/Eucla", ],
    "+08:00": ["Asia/Kuching", "Asia/Chungking", "Etc/GMT-8", "Australia/Perth", "Asia/Macao", "Asia/Macau",
               "Asia/Choibalsan", "Asia/Shanghai", "Asia/Ulan_Bator", "Asia/Chongqing", "Asia/Ulaanbaatar",
               "Asia/Taipei", "Asia/Manila", "PRC", "Asia/Ujung_Pandang", "Asia/Harbin", "Singapore", "Asia/Brunei",
               "Australia/West", "Asia/Hong_Kong", "Asia/Makassar", "Hongkong", "Asia/Kuala_Lumpur", "Asia/Irkutsk",
               "Asia/Singapore", ],
    "-12:00": ["Etc/GMT+12", ],
    "+05:30": ["Asia/Kolkata", "Asia/Colombo", "Asia/Calcutta", ],
    "+09:30": ["Australia/North", "Australia/Darwin", ],
    "-10:00": ["Pacific/Honolulu", "Pacific/Rarotonga", "Pacific/Tahiti", "Pacific/Johnston", "America/Atka",
               "US/Hawaii", "SystemV/HST10", "America/Adak", "US/Aleutian", "Etc/GMT+10", ],

}

FORMATS = {
    "yyyy": "%Y",
    "dd": "%d",
    "MM": "%m",
    "HH": "%H",
    "mm": "%M",
    "ss": "%S"
}

zone_map: Final = dict()


def floor_div(x, y):
    # Python integer division already rounds toward negative infinity.
    return x // y


def floor_mod(x, y):
    # Python modulo already has the divisor's sign, matching floor division.
    return x % y


_SECONDS_PER_DAY = 86400


def _civil_from_days(z):
    """
    Convert days since 1970-01-01 (UTC) to proleptic Gregorian (year, month, day).

    Howard Hinnant's algorithm
    (http://howardhinnant.github.io/date_algorithms.html#civil_from_days).
    Pure-integer math: works for any year representable by a Python int, so it
    does not overflow like datetime.fromtimestamp (capped at year 9999). The
    e6data engine emits dates that decode to years up to ~10^9 (matching Java's
    LocalDate range); this is the only conversion path that can represent them.

    Args:
        z (int): Days since 1970-01-01 (negative = before epoch).

    Returns:
        tuple[int, int, int]: (year, month, day) in the proleptic Gregorian calendar.
    """
    z = z + 719468
    era = (z if z >= 0 else z - 146096) // 146097
    doe = z - era * 146097
    yoe = (doe - doe // 1460 + doe // 36524 - doe // 146096) // 365
    y = yoe + era * 400
    doy = doe - (365 * yoe + yoe // 4 - yoe // 100)
    mp = (5 * doy + 2) // 153
    d = doy - (153 * mp + 2) // 5 + 1
    m = mp + 3 if mp < 10 else mp - 9
    if m <= 2:
        y += 1
    return y, m, d


def _format_iso_year(year):
    """
    Render the year component of an ISO-8601 date the way Java's
    DateTimeFormatter.ISO_LOCAL_DATE does, so connector output matches the
    e6data JDBC driver byte-for-byte:

      - 0 <= year <= 9999  -> "YYYY"        (zero-padded, no prefix)
      - year > 9999        -> "+YYYYY..."   (variable width, '+' prefix)
      - year < 0           -> "-YYYY..."    (zero-padded if 4 digits, '-' prefix)
    """
    if 0 <= year <= 9999:
        return "{:04d}".format(year)
    if year > 9999:
        return "+{}".format(year)
    return "-{:04d}".format(abs(year)) if abs(year) <= 9999 else "-{}".format(abs(year))


_FULL_ZONEINFO_CACHE = {}


def _full_zoneinfo(name):
    """
    Return a zoneinfo.ZoneInfo for the named pytz zone, built from the tz file
    pytz ships so the data version matches pytz, or None when the zone can't be
    loaded. Python 3.8 has no zoneinfo, so there it comes from backports.zoneinfo.
    """
    if not name:
        return None
    if name not in _FULL_ZONEINFO_CACHE:
        zone = None
        try:
            try:
                import zoneinfo
            except ImportError:
                from backports import zoneinfo
            with pytz.open_resource(name) as fp:
                zone = zoneinfo.ZoneInfo.from_file(fp, key=name)
        except Exception:
            zone = None
        _FULL_ZONEINFO_CACHE[name] = zone
    return _FULL_ZONEINFO_CACHE[name]


def _nearest_minute(offset):
    """Round a UTC offset (timedelta) to whole minutes, half a minute up, as pytz does."""
    return int((offset.total_seconds() + 30) // 60)


def _tz_offset_minutes(tz, ref_seconds=0):
    """
    Best-effort extraction of a UTC offset (in whole minutes) from a pytz tzinfo.

    Used by the datetime formatter to apply the zone numerically, instead of
    constructing a Python datetime (which can't represent years > 9999). Tries
    tz.utcoffset(None) first — works directly for pytz.UTC and pytz.FixedOffset,
    which is what timezone_from_offset() actually returns in practice. For named
    zones it falls back to the offset in force at the UTC instant ref_seconds,
    with the instant clamped to years 2-9999 so it never hits the Python
    datetime limits. That lookup reads the zone's full transition table with
    zoneinfo, from the tz file pytz ships, because pytz itself only reads the
    32-bit part of the file and so has no transitions before 1901-12-13 (it would
    give New York its 1883 local mean time in 1900). If the zone can't be loaded
    that way it asks pytz with tz.fromutc(). Old offsets can include seconds
    (Manaus was -04:00:04 until 1914), so the result is rounded to the nearest
    minute.

    Args:
        tz: A tzinfo / pytz timezone object, or None.
        ref_seconds (int): Epoch seconds used to construct the probe datetime
            for named zones. Ignored for fixed-offset / UTC.

    Returns:
        int: Offset minutes east of UTC. 0 when tz is None or cannot be probed.
    """
    if tz is None:
        return 0
    try:
        offset = tz.utcoffset(None)
        if offset is not None:
            return _nearest_minute(offset)
    except (TypeError, AttributeError, ValueError):
        pass
    # Fallback for named timezones: the offset in force at that UTC instant.
    try:
        from datetime import datetime as _dt, timedelta as _td
        seconds = max(-62104060800, min(ref_seconds, 253370764800))  # clamp to years 2-9999
        probe = _dt(1970, 1, 1) + _td(seconds=seconds)
        zone = _full_zoneinfo(getattr(tz, 'zone', None))
        if zone is not None:
            offset = zone.fromutc(probe.replace(tzinfo=zone)).utcoffset()
        else:
            offset = tz.fromutc(probe.replace(tzinfo=tz)).utcoffset()
        if offset is not None:
            return _nearest_minute(offset)
    except Exception:
        pass
    return 0


def format_iso_date_from_epoch_micros(epoch_micros):
    """
    Format epoch microseconds (UTC) as an ISO-8601 date string with Java
    LocalDate-style expanded-year support.

    Pipeline: micros -> seconds -> days -> (year, month, day) -> string.
    All steps are pure-int, so this never raises ValueError on year overflow
    the way datetime.fromtimestamp(...).strftime(...) does for years > 9999.

    Examples:
        format_iso_date_from_epoch_micros(1770854400000000) -> "2026-02-12"
        format_iso_date_from_epoch_micros(308847859200000000) -> "+11756-12-31"
        format_iso_date_from_epoch_micros(0) -> "1970-01-01"

    Args:
        epoch_micros (int): Microseconds since 1970-01-01T00:00:00Z (may be negative).

    Returns:
        str: ISO-8601 date. Years 0-9999 unprefixed, others with '+' / '-'.
    """
    epoch_seconds = floor_div(epoch_micros, 1_000_000)
    days = floor_div(epoch_seconds, _SECONDS_PER_DAY)
    y, mo, d = _civil_from_days(days)
    return "{}-{:02d}-{:02d}".format(_format_iso_year(y), mo, d)


def format_iso_datetime_from_epoch_micros(epoch_micros, tz=None, separator='T',
                                          include_millis=True, include_offset=True):
    """
    Format epoch microseconds as an ISO-8601 datetime string with Java
    LocalDateTime / OffsetDateTime-style expanded-year support.

    The zone is applied numerically via _tz_offset_minutes(), so we never need
    to construct a Python datetime — that's what allows the formatter to handle
    years outside [1, 9999] without raising.

    Single function with knobs to cover the three format variants the connector
    historically emitted from datetime.strftime / datetime.isoformat:

      - Row-wise DATETIME (read_values_from_array):
            separator=' ', include_millis=False, include_offset=False
            -> "2026-02-12 00:00:00"

      - Chunk-wise DATETIME / TIMESTAMP_TZ (get_column_from_chunk), defaults:
            separator='T', include_millis=True, include_offset=True
            -> "2026-02-12T00:00:00.123+00:00"
            -> "+11756-12-31T00:00:00.000+00:00"  (year-overflow case)

    Args:
        epoch_micros (int): Microseconds since 1970-01-01T00:00:00Z.
        tz: pytz timezone (UTC / FixedOffset / named); None means UTC.
        separator (str): Between date and time (typically 'T' or ' ').
        include_millis (bool): Append '.sss' from sub-second microseconds.
        include_offset (bool): Append '+HH:MM' / '-HH:MM' UTC offset suffix.

    Returns:
        str: ISO-8601 datetime string.
    """
    epoch_seconds_utc = floor_div(epoch_micros, 1_000_000)
    offset_minutes = _tz_offset_minutes(tz, ref_seconds=epoch_seconds_utc)
    local_micros = epoch_micros + offset_minutes * 60 * 1_000_000
    epoch_seconds = floor_div(local_micros, 1_000_000)
    micros_of_second = floor_mod(local_micros, 1_000_000)
    days = floor_div(epoch_seconds, _SECONDS_PER_DAY)
    sec_of_day = floor_mod(epoch_seconds, _SECONDS_PER_DAY)
    y, mo, d = _civil_from_days(days)
    h = sec_of_day // 3600
    mi = (sec_of_day % 3600) // 60
    s = sec_of_day % 60
    out = "{}-{:02d}-{:02d}{}{:02d}:{:02d}:{:02d}".format(
        _format_iso_year(y), mo, d, separator, h, mi, s)
    if include_millis:
        out += ".{:03d}".format(micros_of_second // 1000)
    if include_offset:
        sign = '+' if offset_minutes >= 0 else '-'
        tot = abs(offset_minutes)
        out += "{}{:02d}:{:02d}".format(sign, tot // 60, tot % 60)
    return out


def timezone_from_offset(offset_string) -> pytz:
    # Parse the offset string into hours and minutes
    sign = -1 if offset_string[0] == "-" else 1
    if ":" in offset_string:
        if offset_string in zone_map:
            return zone_map[offset_string]
        with_out_sign = offset_string[1:]
        hours_minutes = with_out_sign.split(":")
        hours = int(hours_minutes[0])
        minutes = int(hours_minutes[1])
        total_minutes = (hours * 60 + minutes) * sign
        fixed_offset = pytz.FixedOffset(total_minutes)
        zone_map[offset_string] = fixed_offset
        return pytz.FixedOffset(total_minutes)
    else:
        return pytz.UTC if offset_string == 'Z' else pytz.timezone(offset_string)


def get_format(str_format):
    if str_format is None or len(str_format) == 0:
        return "%Y-%m-%d %H:%M:%S"
    return FORMATS[str_format]


def get_zone(zone):
    if zone is None or len(zone) == 0:
        return "UTC"
    return TIME_ZONES[zone][0]
