MACRO story_mail
; mail type, species (0 for none), sender, line 1, line 2
	dw \1, \2
.message\@:
	db \4, "<NEXT>", \5
	assert @ - .message\@ <= MAIL_MSG_LENGTH, "letter is too long"
	ds MAIL_MSG_LENGTH + 1 - (@ - .message\@), '@'
.sender\@:
	db \3
	assert @ - .sender\@ < PLAYER_NAME_LENGTH, "sender is too long"
	ds PLAYER_NAME_LENGTH - (@ - .sender\@), '@'
ENDM

StoryMail:
; entries correspond to STORYMAIL_* constants
	table_width STORYMAIL_LENGTH
	story_mail EON_MAIL, 0, "ELM", \
		"EEVEE evolves in", \
		"new places!"
	story_mail MIRAGE_MAIL, 0, "SAMUEL", \
		"Catch all 26 and", \
		"who knows what?"
	story_mail LOVELY_MAIL, 0, "KURT", \
		"ROCKETS are near", \
		"Guard your EGGS"
	story_mail LITEBLUEMAIL, 0, "GRANNY", \
		"ROCKETS used my", \
		"shop! I'm safe."
	story_mail MORPH_MAIL, 0, "ROCKET", \
		"Cargo goes under", \
		"SAFFRON CITY."
	story_mail PORTRAITMAIL, EEVEE, "SIS", \
		"BILL is home! He", \
		"brought EEVEE!"
	assert_table_length NUM_STORYMAIL
