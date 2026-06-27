with source as (

    select *

    from {{ source('raw','telegram_messages') }}

)

select

    message_id,

    channel_name,

    cast(message_date as timestamp) as message_date,

    trim(message_text) as message_text,

    has_media,

    image_path,

    cast(views as integer) as views,

    cast(forwards as integer) as forwards,

    length(message_text) as message_length,

    case

        when image_path is null then false

        else true

    end as has_image

from source

where

message_text is not null

and trim(message_text) <> ''