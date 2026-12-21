FernHollow_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, FernHollow_OnFrame
	.byte 0

FernHollow_OnFrame:
	map_script_2 VAR_ANCIENT_STORY, 0, FernHollow_EventScript_Awakening
	.2byte 0

@ Runs once at the start of a new game, so the player can never reach the ferns without a partner.
FernHollow_EventScript_Awakening::
	lockall
	setvar VAR_ANCIENT_STORY, 1
	setrespawn HEAL_LOCATION_FERN_HOLLOW
	msgbox FernHollow_Text_Awakening, MSGBOX_DEFAULT
	setflag FLAG_SYS_POKEMON_GET
	setflag FLAG_SYS_POKEDEX_GET
	setflag FLAG_SYS_B_DASH
	givemon SPECIES_MOSSIB, 5
	playfanfare MUS_RG_OBTAIN_KEY_ITEM
	message FernHollow_Text_GotMossib
	waitmessage
	waitfanfare
	giveitem ITEM_POKE_BALL, 10
	giveitem ITEM_POTION, 3
	msgbox FernHollow_Text_GoEast, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

FernHollow_EventScript_Elder::
	lock
	faceplayer
	msgbox FernHollow_Text_ElderRest, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FernHollow_EventScript_ElderNo
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox FernHollow_Text_ElderHealed, MSGBOX_DEFAULT
	release
	end

FernHollow_EventScript_ElderNo::
	msgbox FernHollow_Text_GoEast, MSGBOX_DEFAULT
	release
	end

FernHollow_EventScript_Trader::
	lock
	faceplayer
	message FernHollow_Text_Trader
	waitmessage
	pokemart FernHollow_Mart_Items
	msgbox FernHollow_Text_TraderBye, MSGBOX_DEFAULT
	release
	end

	.align 2
FernHollow_Mart_Items::
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_NONE

FernHollow_EventScript_Child::
	msgbox FernHollow_Text_Child, MSGBOX_NPC
	end

FernHollow_EventScript_Mossib::
	lock
	faceplayer
	playmoncry SPECIES_MOSSIB, CRY_MODE_NORMAL
	msgbox FernHollow_Text_Mossib, MSGBOX_DEFAULT
	waitmoncry
	release
	end

FernHollow_EventScript_Slab::
	msgbox FernHollow_Text_Slab, MSGBOX_SIGN
	end

FernHollow_EventScript_Fire::
	msgbox FernHollow_Text_Fire, MSGBOX_SIGN
	end

FernHollow_Text_Awakening::
	.string "ELDER: Easy now, {PLAYER}. You fell\n"
	.string "out of a light with no fire in it.\p"
	.string "This is FERN HOLLOW. The hills are\n"
	.string "young here, and so are the beasts.\p"
	.string "You will not last a night alone.\n"
	.string "This one has been watching you.$"

FernHollow_Text_GotMossib::
	.string "{PLAYER} befriended a MOSSIB!$"

FernHollow_Text_GoEast::
	.string "ELDER: Something sings in the tall\n"
	.string "ferns after dark. And past the trees\l"
	.string "in the east, the red ground hums.\p"
	.string "Learn what they are. Perhaps one\n"
	.string "of them knows your way home.$"

FernHollow_Text_ElderRest::
	.string "ELDER: Sit by the fire a while?$"

FernHollow_Text_ElderHealed::
	.string "ELDER: There. Warm feet, brave\n"
	.string "hearts. Off you go.$"

FernHollow_Text_Trader::
	.string "Shiny things for useful things!$"

FernHollow_Text_TraderBye::
	.string "Mind the tar out there.$"

FernHollow_Text_Child::
	.string "I left berries by the ferns, and a\n"
	.string "voice sang me a thank-you!$"

FernHollow_Text_Mossib::
	.string "MOSSIB: Mrrsss…$"

FernHollow_Text_Slab::
	.string "Carved marks: a hut, a fern,\n"
	.string "and an arrow pointing east.$"

FernHollow_Text_Fire::
	.string "The camp fire. It is never allowed\n"
	.string "to go out.$"
