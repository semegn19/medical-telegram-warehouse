from sqlalchemy import text


def get_top_products(db, limit: int):

    query = text("""

        WITH words AS (

            SELECT

                lower(regexp_split_to_table(message_text, '\s+')) AS word

            FROM analytics.fct_messages

            WHERE message_text IS NOT NULL

        )

        SELECT

            word,

            COUNT(*) AS mentions

        FROM words

        WHERE length(word) > 3

        GROUP BY word

        ORDER BY mentions DESC

        LIMIT :limit;

    """)

    result = db.execute(query, {"limit": limit})

    return [

        {

            "product": row.word,

            "mentions": row.mentions

        }

        for row in result

    ]


def get_channel_activity(db, channel_name: str):

    query = text("""

        SELECT

            c.channel_name,

            COUNT(*) AS total_posts,

            AVG(f.views) AS avg_views,

            AVG(f.forwards) AS avg_forwards

        FROM analytics.fct_messages f

        JOIN analytics.dim_channels c

        ON f.channel_key = c.channel_key

        WHERE lower(c.channel_name)=lower(:channel)

        GROUP BY c.channel_name;

    """)

    row = db.execute(

        query,

        {"channel": channel_name}

    ).fetchone()

    return row


def search_messages(db, keyword: str, limit: int):

    query = text("""

        SELECT

            f.message_id,

            c.channel_name,

            d.full_date,

            f.message_text,

            f.views,

            f.forwards

        FROM analytics.fct_messages f

        JOIN analytics.dim_channels c

            ON f.channel_key=c.channel_key

        JOIN analytics.dim_dates d

            ON f.date_key=d.date_key

        WHERE lower(f.message_text)

            LIKE lower(:keyword)

        ORDER BY d.full_date DESC

        LIMIT :limit;

    """)

    result = db.execute(

        query,

        {

            "keyword": f"%{keyword}%",

            "limit": limit

        }

    )

    return [

        {

            "message_id": r.message_id,

            "channel_name": r.channel_name,

            "message_date": str(r.full_date),

            "message_text": r.message_text,

            "views": r.views,

            "forwards": r.forwards

        }

        for r in result

    ]


def visual_content_stats(db):

    query = text("""

        SELECT

            c.channel_name,

            COUNT(*) AS total_messages,

            SUM(

                CASE

                    WHEN f.has_image

                    THEN 1

                    ELSE 0

                END

            ) AS images,

            ROUND(

                100.0 *

                SUM(

                    CASE

                        WHEN f.has_image

                        THEN 1

                        ELSE 0

                    END

                ) /

                COUNT(*),

                2

            ) AS image_percentage

        FROM analytics.fct_messages f

        JOIN analytics.dim_channels c

        ON f.channel_key=c.channel_key

        GROUP BY c.channel_name

        ORDER BY image_percentage DESC;

    """)

    result = db.execute(query)

    return [

        {

            "channel_name": r.channel_name,

            "total_messages": r.total_messages,

            "images": r.images,

            "image_percentage": float(r.image_percentage)

        }

        for r in result

    ]